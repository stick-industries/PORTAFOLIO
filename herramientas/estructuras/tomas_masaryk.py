def pisos(w):
    for z in (2.7, 6.6):
        for x in (-4.5, 0, 4.5):
            for y in (-5, 0, 5): foco((x, y, z), w, '#ffc583', .9)
def heroe(): noche(); pisos(42); camara((17, -21, 1.6), (.2, -.4, 3.9), 37, 1.6, recta=True)
def dia1(): dia(); camara((-18, -20, 1.7), (0, 0, 4.0), 37, 1.6, recta=True)
def frente(): noche(); pisos(42); camara((1, -27, 1.6), (.4, 0, 3.9), 41, 1.6, recta=True)
def entrepiso(): dia(-80); S.view_settings.exposure = .9; camara((-5.6, -6.6, 1.65), (3, 5, 3.1), 19, 1.6)
def aerea(): dia(); camara((-20, -21, 22), (0, 0, 3.2), 40, 1.6)
def cimiento():
    """Zapatas y vigas de cimentacion en rayos X, con su refuerzo."""
    rayosx()
    for o in OBJ: o.hide_render = max(v.co.z for v in o.data.vertices) > 1 and o['c'] != 'columna' or o['c'] == 'losa'
    camara((-14, -16, 10.5), (.5, .3, .5), 34, 1.6)
TOMAS = dict(heroe=heroe, dia=dia1, frente=frente, entrepiso=entrepiso, aerea=aerea, cimiento=cimiento)
