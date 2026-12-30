"""De los PNG de Blender a los webp del sitio (1600 y @2x). Uso, desde la raiz: python herramientas/estructuras/convierte.py <carpeta que contiene tomas/>
Despues: python herramientas/preparar-tallas.py y node herramientas/preparar-enlaces.mjs"""
import sys,os,glob
from PIL import Image
S,R=sys.argv[1],'assets/renders'
O={'gambita':('gambita','heroe acero entrepiso nudo dia aerea'),'loma':('lote132','heroe piscina frente interior dia aerea'),'masaryk':('masaryk','heroe dia entrepiso cimiento frente aerea'),'vestier':('vestier','vestier isla zapateros alcoba')}
for o,(arch,ts) in O.items():
    for i,t in enumerate(ts.split(),1 if arch=='vestier' else 11):
        f=f'{S}/tomas/{o}-{t}.png'
        if not os.path.exists(f): print('falta',f); continue
        im=Image.open(f).convert('RGB')
        im.save(f'{R}/{arch}-{i:02d}@2x.webp','WEBP',quality=84,method=6)
        im.resize((1600,round(im.height*1600/im.width)),Image.LANCZOS).save(f'{R}/{arch}-{i:02d}.webp','WEBP',quality=84,method=6)
        print(arch,i,im.size,os.path.getsize(f'{R}/{arch}-{i:02d}.webp')//1024,'KB',os.path.getsize(f'{R}/{arch}-{i:02d}@2x.webp')//1024,'KB')
