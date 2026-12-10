import json, subprocess, re
from pathlib import Path
def git(*args):
    return subprocess.check_output(['git', *args])
campaigns=json.loads(Path('data/campaigns.json').read_text(encoding='utf-8'))
files={}
for entry in git('ls-tree','-r','-z','-l','HEAD').decode().split('\0'):
    if not entry: continue
    meta,path=entry.split('\t',1)
    mode,kind,sha,size=meta.split()
    if kind=='blob': files[path]={'sha':sha,'size':int(size)}
result={'version':1,'campaigns':[]}
for c in campaigns:
    directory=c['file'].rsplit('/',1)[0]+'/'
    result['campaigns'].append({**c,'revision':files[c['file']]['sha'],'images':[{'path':p[len(directory):],**v} for p,v in sorted(files.items()) if p.startswith(directory+'images/') and re.search(r'\.(png|jpe?g|webp|avif|gif)$',p,re.I)]})
Path('data/sync-index.json').write_text(json.dumps(result,ensure_ascii=False,separators=(',',':'))+'\n',encoding='utf-8')
