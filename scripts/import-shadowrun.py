"""Import public Shadowrun records and portraits, without writing to Supabase."""
import hashlib, json, shutil, tempfile, time
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.parse import quote, urlencode
from urllib.error import HTTPError
BASE = "https://alzcnmmxumcqiermylik.supabase.co"
KEY = "sb_publishable_jqzqRJzA-Bj5p7d_T7OMnw_h9hlzsV2"
JOURNAL = 'https://raw.githubusercontent.com/foucherp/kagami-ren-journal/main/'
ROOT = Path('data/shadowrun')
CAMPAIGNS = Path('data/campaigns.json')
def request(url, headers=None, limit=12*1024*1024):
    for attempt in range(3):
        try:
            with urlopen(Request(url,headers={'User-Agent':'CharacterDirectory/0.7',**(headers or {})}),timeout=40) as r:
                body=r.read(limit+1)
                if len(body)>limit: raise ValueError('Response too large')
                return body
        except HTTPError as e:
            if e.code in (400,401,403,404) or attempt==2: raise
        except OSError:
            if attempt==2: raise
        time.sleep(2**attempt)
def read_json(url,headers=None):
    return json.loads(request(url,headers))
def rows():
    out=[]
    for offset in range(0,100000,500):
        params=urlencode({'select':'character_id,name,role,kind,episode,image,legacy_path,info,image_storage_path','order':'character_id.asc','limit':500,'offset':offset})
        part=read_json(BASE+'/rest/v1/characters?'+params,{'apikey':KEY})
        if not isinstance(part,list): raise ValueError('Invalid database response')
        out.extend(part)
        if len(part)<500: break
    else: raise ValueError('Too many records')
    if not out: raise ValueError('Empty database: refusing import')
    return out
def portrait(r):
    path=r.get('image_storage_path')
    if r['character_id']=='team:hesperis': path='legacy/team/Hesperis.jpeg'
    urls=[]
    if path: urls.append(BASE+'/storage/v1/object/public/character-portraits/'+quote(path,safe='/'))
    legacy=r.get('image')
    if legacy and legacy.startswith('images/') and '..' not in legacy.split('/'):
        urls.append(JOURNAL+quote(legacy,safe='/'))
    if not urls: return None
    # Prefer the current Supabase portrait. Only legacy records with no storage
    # path use GitHub; do not silently replace a current portrait on error.
    body=request(urls[0])
    from PIL import Image
    from io import BytesIO
    with Image.open(BytesIO(body)) as img:
        ext={'JPEG':'jpeg','PNG':'png','WEBP':'webp','GIF':'gif'}.get(img.format)
        if not ext: raise ValueError('Unsupported portrait format')
        img.verify()
    return body,ext
def main():
    data=rows()
    ids=set()
    people=[]
    with tempfile.TemporaryDirectory(dir='data') as tmp:
        stage=Path(tmp)/'shadowrun'
        (stage/'images').mkdir(parents=True)
        for r in data:
            ident=r.get('character_id')
            if not isinstance(ident,str) or not ident or ident in ids: raise ValueError('Invalid or duplicate character ID')
            ids.add(ident)
            info=r.get('info') or {}
            if not isinstance(info,dict): raise ValueError('Invalid character metadata')
            name=info.get('nom') or r.get('name')
            if not isinstance(name,str) or not name.strip(): raise ValueError('Missing character name')
            kind=r.get('kind') or ''
            category={'team':'Shadowrunners','common':'Contacts communs'}.get(kind,'Contacts '+kind.capitalize() if kind else 'Autres contacts')
            p={'id':ident,'nom':name,'categories':[category]}
            role=info.get('role') or r.get('role')
            if role: p['role']=role
            for key in ('alias','identite_civile','metatype','affiliation','statut','description','premiere_apparition','reseau','loyaute'):
                if info.get(key) is not None and info.get(key)!='': p[key]=info[key]
            if r.get('episode'): p['episode']=r['episode']
            if ident=='team:silk' and not p.get('alias'): p['alias']='Aya / Onee-chan'
            if ident=='team:vesper' and not p.get('alias'): p['alias']='Ren / Kagami Ren'
            result=portrait(r)
            if result:
                body,ext=result
                file='images/'+hashlib.sha256(ident.encode()).hexdigest()[:24]+'.'+ext
                (stage/file).write_bytes(body)
                p['illustration']=file
            people.append(p)
        if ROOT.exists():
            old=json.loads((ROOT/'personnages.json').read_text(encoding='utf-8'))
            if len(people)<len(old)*0.8: raise ValueError('Unexpected loss of more than 20% of characters')
        if not any(p.get('illustration') for p in people): raise ValueError('No portraits: refusing import')
        (stage/'personnages.json').write_text(json.dumps(people,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        campaigns=json.loads(CAMPAIGNS.read_text(encoding='utf-8'))
        campaigns=[c for c in campaigns if c['id']!='shadowrun']
        campaigns.append({'id':'shadowrun','title':'Shadowrun','file':'data/shadowrun/personnages.json'})
        if ROOT.exists(): shutil.rmtree(ROOT)
        shutil.copytree(stage,ROOT)
        CAMPAIGNS.write_text(json.dumps(campaigns,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(f'{len(people)} characters, {sum(bool(p.get("illustration")) for p in people)} portraits')
if __name__=='__main__': main()
