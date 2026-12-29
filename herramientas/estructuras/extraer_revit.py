"""Saca la geometria de un modelo de Revit a un json. Se ejecuta dentro de Revit (StickAPI, /stick/eval) sobre una COPIA:
abre RUTA en segundo plano, solo lee, y lo cierra sin guardar. Antes de correrlo, definir RUTA (la copia) y SALE (el json)."""
# Lectura: saca la geometria del modelo (solo lee)
import json, time
def saca(d, ruta, tope=40.0):
    t0=time.time()
    C=DB.BuiltInCategory
    cats=[('viga',C.OST_StructuralFraming),('columna',C.OST_StructuralColumns),('losa',C.OST_Floors),('cimiento',C.OST_StructuralFoundation),('escalera',C.OST_Stairs),('muro',C.OST_Walls),('cubierta',C.OST_Roofs)]
    op=DB.Options(); op.DetailLevel=DB.ViewDetailLevel.Fine
    sal={'mallas':[],'barras':[],'cuenta':{}}
    def solidos(g,acc):
        for o in g:
            if isinstance(o,DB.Solid):
                if o.Faces.Size>0 and o.Volume>1e-6: acc.append(o)
            elif isinstance(o,DB.GeometryInstance): solidos(o.GetInstanceGeometry(),acc)
    for n,c in cats:
        els=list(DB.FilteredElementCollector(d).OfCategory(c).WhereElementIsNotElementType())
        sal['cuenta'][n]=len(els)
        for e in els:
            if time.time()-t0>tope: sal['corte']=True; break
            try: g=e.get_Geometry(op)
            except Exception: continue
            if g is None: continue
            acc=[]; solidos(g,acc)
            V=[];F=[]
            for s in acc:
                for f in s.Faces:
                    m=f.Triangulate(0.5)
                    if m is None: continue
                    b=len(V)
                    for v in m.Vertices: V.append([round(v.X*.3048,4),round(v.Y*.3048,4),round(v.Z*.3048,4)])
                    for i in range(m.NumTriangles):
                        q=m.get_Triangle(i); F.append([b+int(q.get_Index(0)),b+int(q.get_Index(1)),b+int(q.get_Index(2))])
            if F:
                ty=d.GetElement(e.GetTypeId())
                sal['mallas'].append({'c':n,'id':str(e.Id.Value),'t':''.join([x if 31<ord(x)<127 else '?' for x in (DB.Element.Name.__get__(ty) if ty else '')]),'v':V,'f':F})
    rb=list(DB.FilteredElementCollector(d).OfCategory(C.OST_Rebar).WhereElementIsNotElementType())
    sal['cuenta']['acero']=len(rb)
    for r in rb:
        if time.time()-t0>tope: sal['corte']=True; break
        try:
            dia=d.GetElement(r.GetTypeId()).BarNominalDiameter*.3048
            for i in range(r.NumberOfBarPositions):
                cs=r.GetTransformedCenterlineCurves(False,False,False,DB.Structure.MultiplanarOption.IncludeAllMultiplanarCurves,i)
                P=[]
                for cu in cs:
                    for p in cu.Tessellate(): 
                        q=[round(p.X*.3048,4),round(p.Y*.3048,4),round(p.Z*.3048,4)]
                        if not P or P[-1]!=q: P.append(q)
                sal['barras'].append({'d':round(dia,4),'p':P,'h':str(r.GetHostId().Value)})
        except Exception as ex: sal['err']=str(ex)
    f=open(ruta,'w'); f.write(json.dumps(sal)); f.close()
    return [d.Title,sal['cuenta'],len(sal['mallas']),len(sal['barras']),sal.get('corte'),sal.get('err'),round(time.time()-t0,1)]


def cierra(sender,a):
    try: a.OverrideResult(2)
    except Exception: pass
uiapp.DialogBoxShowing += cierra
try:
    mp=DB.ModelPathUtils.ConvertUserVisiblePathToModelPath(RUTA)
    o=DB.OpenOptions(); o.Audit=False
    try:
        td=DB.TransmissionData.ReadTransmissionData(mp)
        if td is not None:
            for i in td.GetAllExternalFileReferenceIds():
                r=td.GetLastSavedReferenceData(i)
                if r.ExternalFileReferenceType in (DB.ExternalFileReferenceType.RevitLink,DB.ExternalFileReferenceType.CADLink):
                    td.SetDesiredReferenceData(i,r.GetPath(),r.PathType,False)
            td.IsTransmitted=True
            DB.TransmissionData.WriteTransmissionData(mp,td)
    except Exception: pass
    d=uiapp.Application.OpenDocumentFile(mp,o)
    try: result=saca(d,SALE)
    finally: d.Close(False)
finally:
    uiapp.DialogBoxShowing -= cierra
