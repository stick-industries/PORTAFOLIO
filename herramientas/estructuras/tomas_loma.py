def pisos(w):
    for z in (-1, 2.9, 6.2):
        for x in (-6.5, -2, 2, 6.5):
            for y in (-3.5, 0, 4):
                if z > 0 or y < 1: foco((x, y, z), w, '#ffc583', .9)
def heroe(): noche(); pisos(42); camara((19, -25, -1.4), (0, -1, 2.3), 27, 1.6, recta=True)
def frente(): noche(); pisos(42); camara((0, -29, -1.4), (0, 0, 2.3), 29, 1.6, recta=True)
def dia1(): dia(); camara((-19, -25, -1.4), (0, -1, 2.4), 27, 1.6, recta=True)
def interior(): dia(-80); S.view_settings.exposure = .9; camara((-7.6, -6, 2.4), (4, 5, 3.6), 20, 1.6)
def aerea(): dia(-150); camara((-25, -27, 27), (0, 0, 1.6), 38, 1.6)
def piscina(): noche(); pisos(42); camara((9.5, -15, 1.2), (-2, -1, 1.6), 24, 1.6)
TOMAS = dict(heroe=heroe, frente=frente, dia=dia1, interior=interior, aerea=aerea, piscina=piscina)
