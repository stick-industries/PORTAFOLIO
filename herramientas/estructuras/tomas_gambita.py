def pisos(w):
    for z in (2.0, 5.2, 8.4):
        for y in (-5.5, -1.8, 2, 5.5): foco((.6, y, z), w, '#ffc583', .9)
def heroe(): noche(); pisos(42); camara((15, -21, 1.6), (.4, -.4, 5.9), 27, 1.6, recta=True)
def dia1(): dia(); camara((-16, -21, 1.7), (0, -.4, 6.4), 24, 1.6, recta=True)
def acero(): rayosx(); camara((-20, -24, 10), (0, 0, 5.4), 35, 1.6)
def nudo(): rayosx(); camara((-6.2, -9.6, 7.6), (-2.9, -6.2, 6.0), 36, 1.6, foco_=(-3.2, -6.6, 6.2), f=1.4)
def entrepiso(): dia(-80); S.view_settings.exposure = .9; camara((2.6, -7.6, 4.75), (-.6, 5, 5.5), 19, 1.6)
def aerea(): dia(); camara((-23, -23, 27), (0, 0, 4.6), 38, 1.6)
def alta(): noche(); pisos(42); camara((14, -20, 1.6), (.3, -.4, 6.1), 27, .8, recta=True)
TOMAS = dict(heroe=heroe, dia=dia1, acero=acero, nudo=nudo, entrepiso=entrepiso, aerea=aerea, alta=alta)
