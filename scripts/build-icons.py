from PIL import Image
with Image.open('icon-contacts.jpg') as source:
    source=source.convert('RGB')
    for size, name in [(180,'apple-touch-icon.png'),(192,'icon-192.png'),(512,'icon-512.png')]:
        source.resize((size,size),Image.Resampling.LANCZOS).save(name,format='PNG',optimize=True)
