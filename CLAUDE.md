# PORTAFOLIO — STICK INDUSTRIES · Kevin Gil

CV interactiva y portafolio de visualización arquitectónica.

> No busca vender: busca **mostrar el trabajo**. Es la carta de presentación
> de Kevin Gil como ingeniero civil y visualizador, bajo la marca
> **STICK INDUSTRIES**.

## Estado actual (2026-12-28)
**Qué es:** portafolio web de Kevin Gil (ingeniero civil) bajo su marca personal **STICK INDUSTRIES**: proyectos de arquitectura y estructuras, y su software propio. Un solo `index.html` sin dependencias.
**Versión:** publicada **v51** (2026-12-29, commit `254ba5e`: Bosque de Masaryk, vestier con isla y cinta sin trabas; detalle abajo). Antes: v50 (mismo día: estructuras con tomas nuevas, panel Arquitectura | Estructura con color y animaciones rehechas; detalle abajo). Antes: v49 (mismo día, publicada: panel con todos los proyectos en collage y celular más ligero; detalle abajo). Antes: v48 «por fuera y por dentro» (mismo día, commit `e2b99ba`: proyectos como cinta de tarjetas). Antes: v45 «vitrina» (mismo día, commit `c77118c`: proyectos como hojas de pie que se abren, y logos de Twinmotion y ChatGPT visibles; detalle abajo). Antes: v44 (mismo día, commit `1f4ba1c`: biografía corregida en computador). Antes: **v43 «galaxia y celular»** (2026-12-28), **PUBLICADA el 2026-12-28 con su visto bueno** (commit `4812ea3` en `main`; comprobada en línea a 375 px: `VERSION` v43, galaxia, carrete de 12, 6 apps de todos los días, sin lista de otras, sin errores ni desborde). Falta su prueba en iPhone. Antes: v42 «página de scroll» (commit `be145e6`, https://stick-industries.github.io/PORTAFOLIO/). Comprobada en línea: `VERSION` v42, puerta con Entrar, 2 ventanas de Mac, 7 vistas previas (las siete imágenes responden 200), 8 en lista, 14 hitos en la rueda, sin errores de consola, sin desborde ni imágenes rotas.

### v51, dos proyectos nuevos y cinta sin trabas (2026-12-29) — PUBLICADA el 2026-12-29 con su visto bueno (commit `254ba5e`; comprobada en línea a 1440 y 375 px: `VERSION` v51, las dos fichas, filtros 11/6/1/4, 18 tomas en Estructura, flecha, sin errores, imágenes rotas ni desborde)
Pedido suyo: meter lo que faltaba (el Bosque de Masaryk y el vestier) y revisar el deslizamiento de las tarjetas en el celular («del primero al segundo se siente un poco trabado»).
- **Bosque de Masaryk** (`bosque-de-masaryk`, `masaryk-11…16`), tercera estructura: tomas de Blender desde su modelo de Revit (copia, sin guardar), cámaras en `herramientas/estructuras/tomas_masaryk.py`. El panel Estructura alterna ahora cualquier número de proyectos (antes suponía dos).
- **Vestier con isla** (`vestier-isla`, `vestier-01…04`), en carpintería y como «Propuesta»: es la propuesta 7 del armario, desde su modelo de SketchUp (`tomas_vestier.py`; añade techo, luz, piso, ropa en los tubos y vista de ventana; el mueble no se toca). **Sin nombre de la clienta ni del edificio.**
- Los dos van sin lugar (no está comprobado): si `lugar` es `null`, la ficha no pinta ese dato.
- **La traba de la cinta:** al cambiar de tarjeta se descomprimía el render @2x solo para la luz de fondo (75–191 ms parado). Ahora la luz sale de `LUZ` (miniaturas de 24 px que escribe `preparar-tallas.py`), la vista y el reloj esperan a que la cinta se asiente (`asienta`), y en celular las fotos van en su propia capa y pide el render de 1600. Medido en Chrome a 390 px con el procesador frenado 4 veces: el paso 1→2 recién cargada la página bajó de 100–125 ms a 25–33 ms en su peor cuadro.
- Probada en local a 1440 (oscuro y claro), 768 (claro) y 375 px (oscuro y claro): las dos fichas, filtros (11, 6, 1, 4), 18 tomas en Estructura, abrir y cerrar, flechas; sin errores, imágenes rotas ni desborde. **Sin probar:** iPhone real.
- `preparar-enlaces.mjs` recomprime los `og.jpg` de todos los proyectos aunque no cambien: devolver con git los que no se tocaron.

### v50, tomas de estructura, color por disciplina y animaciones (2026-12-29) — PUBLICADA el 2026-12-29 (push pedido por él en el mismo mensaje)
Pedido suyo sobre la v49 («mucho mejor»): en el panel, primero elegir arquitectura o estructura, y que todo tome su color; cambiar las fotos de las estructuras («están fatales»); revisar la fluidez de todas las animaciones.
- **Panel «Todos los proyectos»**: arriba, `Arquitectura | Estructura` en grande (`.disciplinas`). Las etiquetas (Todos, Vivienda, Corporativo, Carpintería) solo salen en Arquitectura. Todo se tiñe: **beige** (`.tono-arq`) o **azul** (`.tono-est`), en oscuro y claro, también en las fichas (`TONO`). En Estructura cada pieza es una toma distinta (campo `tomas`), alternando Gambita y Lote 132.
- **Tomas nuevas de estructura** (`gambita-11…16`, `lote132-11…16`): renders en Blender desde la geometría real de los modelos de Revit, leídos en copias sin guardar nada; el acero de Gambita es su refuerzo modelado (10 506 barras). Guiones en `herramientas/estructuras/` (`extraer_revit.py` → `tomas_estructuras.py` → `convierte.py`, luego `preparar-tallas.py` y `preparar-enlaces.mjs`). Los planos quedan en la ficha, en una sección «Planos» aparte. Se fue el campo `lamina`; las imágenes viejas 01–09 que ya no se usan siguen en disco.
- **Animaciones** (`abreFicha`, `vuela`): reemplazan a `STICK.ficha` (el núcleo no se tocó), que recortaba con `clip-path` un panel que se desplaza y obligaba al teléfono a repintar en cada cuadro. Ahora solo se mueven `transform` y `opacity`: la foto tocada vuela a la ficha y vuelve a su tarjeta; las apps crecen desde su icono y se recogen en él; el panel sube suave. La galaxia no se redibuja hasta que termina el cierre (`html.de-viaje`) y las vistas previas se cargan al llegar a Software.
- Probada en local a 375, 390×664 (claro), 768 y 1440 px: abrir, cerrar, cerrar a media apertura, cerrar con la ficha desplazada, visor, filtros (10, 6, 1, 3) y enlace directo; peor cuadro 33 ms al abrir y 17 ms al cerrar en el computador. **Sin probar:** iPhone real.

### v49, panel de todos los proyectos y celular más ligero (2026-12-29) — PUBLICADA el 2026-12-29 con su visto bueno
Pedido suyo: «Ver los 12» no le gustaba saliendo abajo (quiere otro panel, como un collage, con todas las etiquetas); y en celular había mucho texto y mucho recorrido, sobre todo en las aplicaciones. **Computador e iPad «se ven exquisitos»: no se tocaron** (salvo el panel).
- **Panel «Todos los proyectos»** (`abreArchivo`): crece desde el botón (`STICK.ficha`) y muestra los 12 en collage sin huecos (`repartoCollage`, `FILAS`: 4, 3 o 2 por fila; `--r` es la proporción de cada pieza). Cada pieza lleva sus etiquetas (Arquitectura o Estructura, y Vivienda, Corporativo o Carpintería); arriba, las mismas como filtros con su cuenta (`ETIQUETAS`), y las piezas viajan a su sitio. Tocar una abre su ficha encima y al cerrar se vuelve al collage. Se fue el mosaico (`#todos`, `.mosaico`, `.carril`).
- **Celular** (todo en `max-width: 767px`): la página bajó de 6 132 a 3 963 px a 375 px, y Software de 2 180 a 796. ATLAS y STICK PRO van de lado con su ventana y una frase (`frase` en `APPS`), y al tocarlas se abre su ficha con todo; las de todos los días son iconos de tres en tres, como en el teléfono; en Sobre mí queda la frase destacada y «Leer más»; el trayecto muestra año y título, y al tocar uno sale su detalle; los programas van en una sola tira.
- Corregido: `.lamina` es la clase de la portada y oscurecía a Gambita en la cinta y en el collage; ahora es `en-plano`.
- Probada en local a 1440, 768 (claro) y 375 px: filtros (12, 10, 2, 6, 1, 3), ficha sobre el panel y cierre de ambos, ficha de ATLAS, sin desborde ni errores. **Sin probar:** iPhone real.

### v48, la cinta mejorada (2026-12-29) — PUBLICADA el 2026-12-29 con su visto bueno (commit `e2b99ba`; comprobada en línea en computador: 8 tarjetas, flechas, ficha abre y cierra, sin imágenes rotas ni desborde)
Pedido suyo sobre la v47: «mejórala». Misma cinta de ocho, con estos cambios (lo que diga la v47 de la barra de abajo ya no vale):
- **Cada vista dice qué espacio es** (`.donde`; el nombre va en `SELECCION` junto al número de la imagen).
- **Tarjetas más grandes**: el contador, las flechas y «Ver los 12» subieron a la cabecera (`.cabeza-obras`, `.cinta-mando`); en celular el título va en un renglón y no hay barra de avance.
- **Profundidad al deslizar** (`--d` por pieza, en `sigueCinta`): la foto se corre dentro del marco y, en celular, las vecinas giran sobre su canto cercano y se asoman.
- **Luz del render detrás de la cinta** (`#luz-obra`, `riega`): dos lienzos de 24 px desenfocados que se cruzan. En claro y oscuro.
- **La ficha nace de la foto que se veía y vuelve a ella** (`abreConFoto` pinta la `.piel` de la ficha sin tocar el núcleo); antes encogía un panel negro.
- «Ver los 12» lleva hasta el mosaico; al ocultarlo, vuelve arriba. Las tarjetas entran en cascada.
- Probada en local a 1440, 768, 390×664 y 375 px: flechas, abrir y cerrar ficha, ver los 12, claro en 390×664; sin desborde ni errores. **Sin probar:** iPhone real (fluidez de la luz y del giro).

### v47 «por fuera y por dentro» (2026-12-29) — salió publicada dentro de la v48
De la cuarta tanda **eligió la 4 (Tres obras)**, «pero con más proyectos, más al estilo del portafolio y algo más modernito». Reemplaza los paños de la v46.
- **Cinta de ocho proyectos** (`#cinta`, `.pieza-obra`; se cambian en `SELECCION`: proyecto, nombre corto y las vistas que pasa): tarjetas 4:5 redondeadas que se pasan de lado, con el nombre debajo del render. Cada una muestra sola su exterior y sus interiores (`vista`, `programa`, cada 2,8 s) y unas rayitas arriba dicen cuál. En computador se alternan las tarjetas visibles (`pasaTurno`) o cambia la que tenga el cursor, y hay flechas; en celular cambia la del centro.
- Título de la sección «Por fuera y por dentro.»; la cifra grande de proyectos pasó a la bajada. «Ver los 12 proyectos» sigue desplegando el mosaico.
- Probada en local a 1440, 768 y 375 px: avance solo, flechas, ficha abre y cierra, ver los 12. Sin desborde ni errores de consola. **Sin probar:** iPhone real.

### Cuarta tanda, desde referencias reales (2026-12-29) — eligió la 4 (ver v47)
De la v46 dijo «nada me convence, revisa los mejores portafolios y dame propuestas». Se abrieron y recorrieron Mir (mir.no), PDA (pda.archi, sitio del día en Awwwards), Nathan Smith (nathansmith.design, sitio del día), Brick Visual, BIG y The Boundary. **Lo que tienen en común:** pocas obras, render grande y quieto, casi nada de texto, página que se recorre normal y ningún truco. Las tandas 1 a 3 eran aparatos (carruseles, cubos, esferas) y por eso no se parecían a un portafolio serio.
`propuestas/proyectos-4.html` (`http://localhost:8899/propuestas/proyectos-4.html`, sin git), cuatro secciones: 1 Sala (de Mir) · 2 Recorrido (de PDA, fondo papel) · 3 Firma (de Nathan Smith, el eslogan fijo y las obras pasan por delante) · 4 Tres obras (de Brick, cada una muestra sola sus interiores). Al tocar una obra se abre su ficha en el sitio. Eligió la 4.

### v46 «selección a sangre» (2026-12-29) — descartada, nunca publicada (la reemplazó la v47)
Tras tres tandas de propuestas, su criterio: **«la idea es mostrar varios proyectos, mas no todos; mejora como los mostrábamos antes, que es la que más medio me convencía»**. Se interpretó «antes» como las hojas a sangre (v13–v40, y su versión con márgenes de la v45).
- **Cinco proyectos escogidos** (`SELECCION`: Cazadores, Cantabria 23, Punta Ruitoque, Coincafex, Gambita; se cambian ahí, con su nombre corto) en paños **de borde a borde** (`.pano` dentro de `#vitrina`): el abierto muestra su render y los demás quedan como ventanas a su propio render, con el nombre legible. La imagen no cambia de tamaño al abrir (`--ancho`/`--alto`, `mideVitrina`), solo se destapa. Pasa sola cada 5,2 s.
- **Celular:** los mismos paños acostados, uno sobre otro, los cinco en una pantalla por encima del dock; un toque abre, otro lleva a la ficha. Deroga el carrete como vista principal.
- **«Ver los 12 proyectos»** (`#ver-todos`) despliega debajo el mosaico con los filtros (carrete en celular), que solo se pinta si lo piden.
- Clase `.pano` y no `.hoja`, que es del núcleo.
- Probada en local a 1440, 768 y 375 px: pasa sola, abre y cierra la ficha, ver todos (12), enlace directo a un proyecto fuera de la selección, sin desborde ni errores. **Sin probar:** iPhone real, modo claro.

### Diez propuestas para «Proyectos» (2026-12-29) — cerrado: no eligió ninguna (ver v46)
Tras publicar la v45 dijo «no me gusta» (tercera forma rechazada: mosaico, lista con escena, hojas) y pidió **diez propuestas en local**. Están en `propuestas/proyectos.html` (un solo archivo, usa los renders reales; no forma parte del sitio): `python herramientas/servir.py 8899` → `http://localhost:8899/propuestas/proyectos.html`. Se cambia con los botones 1–10 o las teclas de número.
1 Carrusel 3D · 2 Cine (render a pantalla completa + miniaturas) · 3 Cinta sin fin (dos filas que corren) · 4 Baraja · 5 Nombres (el render llena el fondo) · 6 Mosaico de una pantalla · 7 Abanico · 8 Carrete · 9 Pantalla dividida · 10 Muro inclinado.
Probadas las diez a 1440 px: cargan, sin imágenes rotas ni errores de consola. **Pendiente: que diga cuál (o qué mezcla) y llevarla al sitio en lugar de la vitrina de hojas.** No está en git (no subir sin que lo pida).

**Segunda tanda (mismo día):** de las diez primeras dijo «todas me parecen basura» y pidió otras diez **que sean chéveres en celular**. Están en `propuestas/proyectos-2.html` (`…/propuestas/proyectos-2.html`), pensadas primero para el dedo (deslizar, arrastrar, tocar) y válidas en computador:
1 Historias (como Instagram) · 2 Rueda vertical · 3 Cartas para deslizar · 4 Órbita · 5 Cubo · 6 Túnel · 7 Portal (círculo que se abre) · 8 Muro que voltea (los 12 en una pantalla) · 9 Holograma (tarjeta que se inclina) · 10 Burbujas (como el Apple Watch).
Probadas a 375 px y 1440 px en el panel: cargan, sin errores de consola; el arrastre de la carta probado con eventos simulados. **Sin probar en su iPhone.** Para el celular: `python -m http.server 8898 --bind 0.0.0.0` → `http://192.168.0.103:8898/propuestas/proyectos-2.html` (`servir.py` solo escucha en el PC). Lección: las diez primeras eran variaciones de carrusel y rejilla de escritorio; él quiere algo que se sienta distinto y que funcione con el dedo. Tampoco está en git.

**Tercera tanda (mismo día):** la segunda tampoco («otras»). `propuestas/proyectos-3.html`: ya no son carruseles ni tarjetas, cada una parte de una idea; varias con WebGL (`lienzo()`):
1 Del plano a la obra (contornos del render como plano; una línea sube y lo construye) · 2 Ascensor · 3 El edificio (los proyectos son pisos) · 4 Constelación (en la galaxia del sitio) · 5 Esfera · 6 Pulverizar · 7 Líquido · 8 Letras (render dentro del nombre) · 9 Valla giratoria · 10 Linterna.
Probadas en el panel a 375 px (las diez) y 1440 px (todas menos 4, 7 y 10), sin errores de consola; deslizar comprobado con eventos simulados en 1, 2, 3, 6, 7, 8 y 9. **Sin probar en su iPhone** (rendimiento de WebGL). Sin git. Pendiente: que elija.

### v45 «vitrina» (2026-12-29) — PUBLICADA el 2026-12-29 con su visto bueno (commit `c77118c`; comprobada en línea a 1024 y 375 px: `VERSION` v45, 12 hojas, pasa sola, la ficha abre y cierra, logos en blanco, carrete en celular, sin errores ni desborde)
Pedido suyo: «rehaz la parte de proyectos, toca hacer mucho scroll; mostrarlos de forma dinámica pero sin cansar», y que los logos de Twinmotion y ChatGPT no se veían.
- **Proyectos = vitrina de HOJAS desde 768 px** (`#vitrina`, `pintaVitrina`, `elige`, `programa`, `mideVitrina`, estado en `VIT`): cada proyecto es una hoja de pie (`.hoja`), una junto a otra en una fila; **la elegida se abre a lo ancho** (`flex-grow: 15`) con su render entero, «03 / 12», disciplina, título, tipo · lugar, imágenes y «Ver proyecto»; las demás quedan en lomo, oscurecidas, con número arriba y el nombre de canto. Cabe en una pantalla (`height: clamp(400px, 100dvh − 330px, 720px)`). **Pasa sola cada 5,2 s** con un hilo de avance; se detiene con el cursor encima, fuera de pantalla, con la pestaña oculta, con una ficha abierta o con «menos movimiento». El cursor sobre una hoja la abre; clic en la abierta lleva a la ficha (con el dedo: un toque abre la hoja, otro la ficha). **Deroga la rejilla del mosaico en computador e iPad.** El celular sigue con el carrete (`#mosaico`, oculto desde 768 px).
- **Primer intento descartado el mismo día** («no me gusta cómo se ve»): una escena grande + una lista de proyectos al lado. Se leía como panel de administración. No volver a una lista para mostrar proyectos: él quiere verlos como imagen.
- El rótulo de la hoja abierta tiene ancho fijo (`--ancho`, lo calcula `mideVitrina`) para que no se recomponga mientras la hoja se abre. Las hojas llevan las clases `obra grande` para heredar el rótulo de las tarjetas.
- **Logos de Twinmotion y ChatGPT:** son negros y el campo `negativo` de `UTILES` no lo leía nadie desde la v41, así que salían negro sobre el disco grafito. Ahora llevan la clase `negativo` (`filter: invert(1)`).
- Probado en local (1440, 820 y 375 px): la vitrina pasa sola, el cursor abre la hoja, la ficha abre y cierra, filtro Estructuras (2) y Todos (12), logos en blanco, carrete del celular «1 / 12», sin errores de consola ni desborde. **Sin probar:** iPad real (el toque doble), modo claro.

### v44 (2026-12-29) — PUBLICADA el 2026-12-29 con su visto bueno (commit `1f4ba1c`; comprobada en línea a 1440 px: `VERSION` v44, biografía a su ancho, 12 tarjetas, sin desplazamiento de lado, sin errores)
Pedido suyo con captura del computador: el texto de Sobre mí salía encimado; y mejorar el apartado de proyectos.
- **Causa del texto encimado:** los párrafos de la biografía usaban la clase `mas`, que **ya es del núcleo** (el botón redondo «más» del dock, línea `.mas { … }`): en computador se pintaban como botones estrechos. Ahora es `bio-mas`. **Antes de nombrar una clase propia, buscarla en los tramos STICK.** En la v43 no se vio porque solo se probó el celular, donde van ocultos.
- **Proyectos:** cada tarjeta lleva número (01…), sello de disciplina a la derecha, título (grande en la destacada), «tipo · lugar», y un renglón con la cuenta de imágenes y «Ver proyecto →» (fijo en la destacada y en el celular; en las demás aparece con el cursor). Con el cursor encima, las otras tarjetas se atenúan y la señalada gana un filo claro. Filas más altas en computador.
- **Sin desplazamiento de lado:** la ventana de Mac inclinada asomaba 20 px a 1440 px; `html { overflow-x: clip }`.
- Probado en local a 1440 px y 375 px: biografía bien, 12 tarjetas, cursor, ficha abre, carrete «1 / 12», sin errores de consola ni desborde.

### v43 «galaxia y celular» (2026-12-28) — publicada
Pedido suyo al ver la v42 en el iPhone: «se ve muy plano», quiere un fondo tipo galaxia que avance con el scroll, y que en celular («donde más se comparte») llame mucho más la atención y haya menos que recorrer.
- **Galaxia** (`<canvas id="galaxia">`, script «LA GALAXIA» antes de ARRANQUE): lienzo fijo detrás de todo. Banda diagonal de polvo pintada una vez en un lienzo aparte + estrellas a varias profundidades (paralaje): al desplazar se avanza por ella y con el scroll rápido dejan estela; quieta, deriva despacio y titila. Semilla fija. Solo neutros con un matiz mínimo; en claro va en grafito sobre papel. No dibuja con la pestaña oculta ni con una ficha abierta; con «menos movimiento» queda quieta y solo acompaña al scroll. **Es también el fondo de la puerta** (sube a `z-index:119` con `html.puerta-puesta` o `.sale` y se funde al entrar). La portada se disuelve en ella por abajo (`mask-image`).
- **Celular (<768 px):** el mosaico pasa a **carrete** (tarjetas 4:5 que se deslizan de lado, con barra de avance `#carril`, «n / 12»); ventana de Mac antes del texto, descripción a 3 líneas y sin la línea de partes; Sobre mí muestra el primer párrafo y «Leer más»; menos aire entre secciones. La página bajó a ~6 100 px de alto a 375 px.
- **Software: solo las principales** (decisión suya): fuera la lista «Otras herramientas» (`filaApp`, `.otras`) en todos los anchos; **MARKET sale de las de todos los días** (`DIARIAS` = BUDGETS, ASSETS, PROJECTS, PDF, LIFE, SHELL). `APPS` conserva las 17 (la cifra «herramientas propias» sigue contándolas).
- Probado en local a 375 px (oscuro y claro) y 1024 px: puerta sobre la galaxia y Entrar, portada, carrete y su ficha (0 imágenes rotas), vista previa de app (carga), «Leer más», sin desborde ni errores de consola; en escritorio el mosaico sigue en rejilla. **Sin probar:** iPhone real (rendimiento del lienzo).

### Qué es la v42 (correcciones suyas a la v41: «me gusta que mantenemos la esencia de antes, pero hay cosas para corregir»)
- **Una sola página que se recorre desplazando** (deroga las cinco pantallas que se cambiaban como en una app). El **dock sigue** (abajo en el celular, de pie a la izquierda desde 768 px): tocarlo lleva a la sección (`irA`, animado cuadro a cuadro) y al desplazar señala por dónde se va (`espia`, `senala`). **Sin Ajustes y sin header** (decisión suya). El tema sigue al del equipo; ya no se guarda `port-tema`.
- **Puerta** (`puerta()`): la flecha se dibuja pequeña con una luz que la recorre, crece hasta ser la del logo, detrás aparece STICK INDUSTRIES y sale el botón **Entrar**. No se abre sola (toque, Intro o Espacio). Con enlace directo (`#software`, `#gambita`) o «menos movimiento» no hay puerta. El logo es el de la v40 (`viewBox 0 0 3572 1412`), en dos SVG apilados: letras y flecha.
- **Portada:** la palabra PORTAFOLIO letra por letra sobre el render de Cantabria 23, eslogan «Lo que no existe, lo construyo.», y al bajar, el panel de proyectos.
- **Proyectos = el mosaico de la v41**, sin cambios (tres tamaños, filtros, la tarjeta crece hasta ser la ficha, visor).
- **Software en tres pesos:** ATLAS y STICK PRO en **ventana de Mac** con sus capturas (pestañas, pasan solas mientras se ven); **BUDGETS, ASSETS, PROJECTS, PDF, MARKET, LIFE y SHELL** (`DIARIAS`) en tarjetas pequeñas que **al tocarlas abren su vista previa** (campo `previa` de `APPS`, imágenes en `assets/suite/capturas/<app>.webp`); el resto (VIAS, QUANTITY, DLI, AROS, TV OS, DRIVE OS, SEND, TAB) en una lista corta. **Salió «Ingeniería en un minuto»** y los grupos (`GRUPOS_APPS`), por decisión suya. Son 17 herramientas.
- **Vistas previas con datos inventados** (nunca los suyos): cada app servida en local con Supabase interceptado y sesión ficticia, capturada con Playwright a 1440×900 en claro. Los guiones quedaron en el scratchpad de la sesión (no en el repo). La de SHELL es un recorte de su maqueta `docs\propuesta-visual\luz.png`.
- **Sobre mí como antes:** texto a la izquierda y a la derecha la **rueda del trayecto** (`HITOS`; se desplaza dentro de su marco y el hito del centro va entero); debajo, tres cifras del catálogo y las herramientas por etapa (`ETAPAS` + `UTILES`). Deroga las tarjetas de la v41.
- Del núcleo se quitaron los tramos que ya no se usan (`pestana.js`, `entrada.js`, `hoja.js`); `python nucleo/copiar.py --revisar` da «al día».
- Direcciones: `#proyectos`, `#software`, `#sobre`, `#contacto` y `#<slug>` (abre la ficha); las páginas `p/<slug>/` siguen sin cambios.
- Escudos, logos de herramientas e íconos de apps van sobre un disco grafito. Claro y oscuro: grafito `#1E1F1F` y papel `#F4F4F2`.

**Dónde está cada cosa:**
- `index.html`: el sitio. Datos arriba del último `<script>`: `CONTACTO`, `PRINCIPALES`, `SECUNDARIOS`, `ESTRUCTURALES`, `HITOS`, `UTILES`, `APPS`, `ETAPAS`, `TALLAS` (los nombres no se cambian: los leen `preparar-enlaces.mjs` y `preparar-tallas.py`).
- `assets/suite/`: íconos de las apps (`preparar-suite.py`; desde el 28-12 también atlas, market, pdf y tab; sin ícono van con `sigla`).
- `herramientas/`: `servir.py` (prueba local, `http://localhost:8899`), `preparar-suite.py`, `preparar-enlaces.mjs`, `preparar-tallas.py`, `preparar-marca.py` (ya no toca `index.html`), `preparar-og.py`.
- Despliegue: push a `main` publica en GitHub Pages. **Push solo con su confirmación.**

**Probado (28-12, local, v42):** 375, 768 y 1024 px, claro y oscuro: puerta y botón Entrar, portada, dock que lleva y señala, mosaico y ficha de proyecto, ventanas de Mac, las siete vistas previas (imágenes cargan), rueda, contacto, enlaces `#seccion`. Sin errores de consola ni desborde horizontal. **Sin probar:** 1440 px reales (el panel de prueba llega a 1024), iPhone y iPad reales.

**Decisiones vigentes que no se re-litigan:**
- Firma STICK INDUSTRIES / Kevin Gil; fuera el mezanine, el certificado de inglés y los nombres de terceros o marcas ajenas; contacto codificado en base64 y `.vcf` al vuelo.
- Cifras calculadas desde el catálogo; láminas estructurales tratadas sobre negro (`preparar-laminas.py`).
- Las apps que guardan datos personales no enlazan.

**Pendientes:**
- ATLAS va como «En desarrollo» con las partes ya publicadas; al unir `norte-acero` se actualiza su ficha.
- Íconos propios para VIAS, DLI, SHELL, TV OS, DRIVE OS y SEND (hoy, sigla). Capturas reales de TV OS, DRIVE OS, SEND y TAB (hoy solo texto).
- `compartir/qr-portafolio.png` y `og.jpg` no se regeneraron. Sobran en disco `assets/estrellas.js`, `assets/seda.js`, `assets/paletas.json`, `assets/datos/tierra.json` y `assets/producto/`: ya nadie los carga; borrarlos con su permiso.
- Lo de abajo («Estado (detalle)», «Arquitectura», «Recorrido», «Lenguaje visual») es **historia hasta la v40**: sirve de referencia, no describe la v41 ni la v42.

## Estado (detalle)

**v40 — «más simple» (PUBLICADO, commit `c6bd814`, 2026-12-14).** Pedido del Señor Stick: se sentía
sobrecargado; lo quiere más sencillo, más Apple, con la barra como en las apps de la v5 del
UI SYSTEM y un fondo más plano que conserve la esencia de galaxia.
- **Riel lateral (G17)** en lugar de la barra superior: `<nav class="menu riel glass-dock" id="menu">`
  con solo la lista de secciones; el JS le pone icono y rótulo (los mismos `DIBUJOS` del dock) y
  una sola píldora blanca (`#gota`, `.riel-pildora`) que viaja a la sección activa, sin seguir al
  puntero y sin rebote (`--curva: cubic-bezier(.32,.72,0,1)`; la píldora del dock usa la misma).
  Se aparta con `body.bloqueado`. El rótulo «STICK INDUSTRIES» de la barra desaparece: la firma
  queda en la entrada, la portada y el pie. `--barra` ya no es un alto de barra sino el aire
  superior de las secciones (1.5rem); `--margen` reserva 92 px para el riel desde 701 px.
- **Fondo:** lienzo `#seda-fondo` pintado UNA vez por el script «LA GALAXIA» (dentro de
  `index.html`): banda diagonal tenue y ~1 000 estrellas de semilla fija. Sin bucle; solo
  repinta al cambiar de tamaño y funde el tinte de la banda 0,55 s al cambiar el filtro.
- **Menos brillo:** vidrio ahumado de la v4 (`--v-*`), base `#070708`; fuera los resplandores y
  bordes de color alrededor de filtro, tarjetas, iconos de apps y logos; fuera la línea de avance
  superior y el texto «Mostrando N proyectos…». El color por disciplina sigue tiñendo lo activo.
- Se borraron las reglas CSS de `.barra`, `.marca`, `.menu` horizontal y `.tema`. Todo lo nuevo
  está en el bloque «v40 — MAS SIMPLE» al final del `<style>`.
- Probado en local a 800, 1024 y 1440 px y a 375 px (dock): entrada, cinco secciones, filtro,
  ficha de proyecto; consola sin errores.

**v39 — rediseño estilo Apple con fondo de galaxia (PUBLICADO, commit `4d77c2d`, 2026-12-06).**
Publicado en https://zafirosad.github.io/PORTAFOLIO/, repositorio público
`ZafiroSad/PORTAFOLIO`.

### v38–v39 — 2026-12-05/06 (integrado a esta bitácora el 2026-12-12 desde el `AGY.md`)

El rediseño lo hizo AGY en modo suplente, iterando en directo con el Señor Stick, y quedó publicado
(v38 `5e69c79`, v39 `4d77c2d`). Decisiones suyas, vigentes:
- **Sin modo claro:** modo oscuro único de estudio (excepción consciente a la regla general del UI SYSTEM).
- **Color por disciplina** que tiñe todo al filtrar: Todos neutro, **Arquitectura beige `#dcc3a1`**,
  **Estructuras azul `#38bdf8`** (`html[data-filtro]`, evento `filtroCambiado`).
- **Proyectos y Estructuras unificados** en un coverflow 3D centrado con filtro jerárquico.
- Letra principal **Century Gothic**; textos secundarios con contraste legible; barra superior de 74 px.
- Fondo de estrellas 3D (v38) que pasó a galaxia realista en negro y grises (v39), con ajustes para celular.
- Trayecto: sin certificado de Inglés B2; todos los hitos con logo; Belval y V3S en blanco sobre
  transparente, sin nombres de terceros.
- STICK SUITE: ventanas de ATLAS y STICK PRO en estilo macOS claro (botones rojo/amarillo/verde) con
  inclinación 3D diagonal.
- Parche de rendimiento en Chrome (2026-12-05): cadencia del fondo limitada (~35 FPS), menos
  `backdrop-filter` y `filter` animados, lecturas de layout cacheadas con `requestAnimationFrame`.

**Pendiente de él:** decidir si quiere una de las 3 ideas con IA que planteó AGY (buscador por intención
`⌘K`, asistente con su información, o cotizador de alcance).

### v37 — 2026-11-25 (PUBLICADO): correcciones del Señor Stick sobre la v36

- **Mezanine fuera** («eso no quiero que entre»): catalogo, imagenes, `visor/`
  y enlace `p/mezanine` retirados.
- **Herramientas**: fuera ATLAS y Excel; ETABS y Python con logo real
  (`assets/logos/etabs.webp`, `python.webp`), no sigla.
- **Suite rehecha**: ATLAS y STICK PRO como DESTACADAS (ventana con capturas
  reales que rotan cada 4,5 s, cifras, partes, boton); el resto en rejilla de
  4 columnas. **Deroga «icono, nunca captura» solo para las destacadas.**
- **Hoja de vida**: se mantiene SU formato de Word (`Downloads\hoja-de-vida\
  actualizar_hoja_de_vida.py` clona sus parrafos). `preparar-cv.mjs` retirado;
  `compartir/kevin-gil-cv.pdf` es ese PDF. El original en Documents no se toco.
- **Estructuras sin «pantallazos»**: Revit no se pudo controlar (aviso
  «complemento sin firma» abierto y el Señor Stick fuera de casa), asi que
  `preparar-laminas.py` TRATA las piezas: la isometria del modelo va «en
  escena» (papel convertido en fondo oscuro con luz central y sombra de
  contacto) y los planos van en NEGATIVO (trazo claro sobre #09090b, acero en
  su color aclarado). En el sitio se ven enteras sobre ese mismo negro: no se
  lee el borde de la imagen. Gambita 9 piezas (portada la isometria, luego la
  isometria en alambre y la PlacaFacil), Lote 132 8 (portada la planta).
  Recortes en fracciones de la pagina tal como se ve (hay paginas rotadas).
- **Pendiente**: si el Señor Stick quiere vistas realistas propias desde
  Revit (copias en `Downloads\vistas-estructurales\modelos`), aceptar el aviso
  en su PC y exportarlas con StickAPI; sustituyen la 01 de cada proyecto.

### v36 — 2026-11-25 (local, sin publicar): estructuras, suite nueva y hoja de vida para empleo

Pedido: actualizar con todo lo nuevo y los certificados, sumar los proyectos
ESTRUCTURALES, mejorar la seccion de apps y rehacer la hoja de vida para
buscar empleo («general, exaltando mis virtudes»).

- **Seccion nueva «Estructuras.»** (`#estructuras`, entre Proyectos y Sobre
  mi; en el menu y en el dock con icono propio). Catalogo `ESTRUCTURALES`
  (Gambita, Lote 132 · Loma Reserva, Mezanine horno 5 t), grupo
  `estructural` en el archivo. Campos nuevos: `alcance` (fichas de lo que hizo
  Kevin, se pintan en la ficha con su texto), `enlace` (modelo 3D) y `lamina`
  (portada dibujo sobre papel: `contain` en la hoja y galeria sobre #f4f4f2).
- **Laminas SIN rotulo ni nombres de terceros** (decision del Señor Stick):
  `herramientas/preparar-laminas.py` recorta REV-11 de Gambita y REV-4 del
  Lote 132 y TAPA en blanco toda linea con «Nicol», «Moreno» o «Acevedo»
  antes de rasterizar. Las del mezanine son capturas del visor (Chrome
  headless con swiftshader, 2x).
- **`visor/mezanine-3d.html`**: copia del visor 3D del mezanine (three.js de
  jsdelivr); la ficha lo abre con «Abrir el modelo 3D». Sin marcas de Belval.
- **Suite**: 10 apps (ATLAS, STICK PRO, VIAS, QUANTITY, DLI, AROS, RECEIPT,
  BUDGETS, ASSETS, LIFE). Fuera PROJECTS (no se usa) y FIT (ahora LIFE). Cada
  app lleva `estado` y, si tiene pagina publica sin cuenta, `url` con boton
  «Abrir». `preparar-suite.py` lee rutas completas (carpetas numeradas), usa
  el alfa del PNG cuando lo trae (isotipo gris de STICK PRO) y escribe
  stickpro, life y receipt. `fit.webp` borrado.
- **Sobre mi**: titular «Ingeniero que construye sus herramientas.», bio
  reescrita (estructura + BIM + software; «diez semestres culminados», sin
  decir que ya es ingeniero graduado). Herramientas en CUATRO etapas: Modelo,
  Calculo, Representacion, Automatizacion; ETABS, ATLAS y Python van con
  sigla en disco (`sigla` en UTILES) porque no hay logo servible.
- **Trayecto** (`HITOS`, ahora con `tipo`): UPB 10 semestres y 4.3;
  practicante ingeniero residente (Belval, sin nombrarla en el sitio); SENA
  pavimento articulado 120 h (2026-11-04); EF SET B2 (2026-03); Google IA
  Practica (2026-01); Claude Code in Action (Anthropic, 2026-04).
- **Hoja de vida** (`preparar-cv.mjs` reescrito): A4, DOS hojas explicitas con
  barra lateral grafito. Hoja 1: perfil, cuatro cifras, experiencia con
  logros (aqui si se nombra Belval), formacion. Hoja 2: cuatro imagenes de
  trabajo, software propio (solo las de ingenieria), certificados. Lo que el
  sitio ya dice se lee del index.html; lo propio del CV vive en la constante
  `CV` del script. Boton del sitio: «PDF · 2 paginas».
- `preparar-enlaces.mjs` incluye ESTRUCTURALES: `p/gambita`, `p/lote-132`,
  `p/mezanine`.
- **Verificado en vivo** (servir.py, :8899): escritorio 1440 y movil 375 sin
  desborde horizontal ni errores de consola; ficha del mezanine con alcance y
  enlace; galeria de Gambita; suite con STICK PRO abierto; PDF de 2 hojas.
- **Pendiente**: publicar (push a main) con el visto bueno del Señor Stick;
  revisar el modo claro de la seccion nueva; si se quiere, una captura propia
  de ATLAS en la suite (la regla «icono, no captura» sigue vigente).

### v35 — 2026-10-01 (PUBLICADO en GitHub Pages)

Pedido: efectos de un reel de referencia (@textura.eu) **en grises**, fondo
**negro**, entrada que **espera** al toque, y la estela como fondo de toda la
pagina. Tras verla publicada, Kevin pidio: volver a la portada de imagen
completa (la de la v34, no en tarjeta), quitar el reel («lo detesto»), boton
blanco con letra negra, y la estela detras de todo con sentido.

- **Negro por defecto**: `--base:#050506`; el tema oscuro manda aunque el
  sistema pida claro (solo pasa a claro si se elige con el disco).
- **LA PUERTA**: la capa de entrada espera. STICK INDUSTRIES sobre la estela y
  un boton blanco con letra negra («Entrar»). Avanza al tocar pantalla o boton,
  o con Intro/Espacio. Enlace directo (#hash) o `prefers-reduced-motion`: sin
  puerta. Mientras espera, `html.puerta` oculta el sitio y bloquea el scroll;
  al abrir, `html.abierto` echa a andar la portada (sus animaciones estaban en
  pausa: los retardos cuentan desde el toque) y la pagina aparece con fundido.
- **Boton de la puerta**: solo texto («Entrar»), pastilla blanca con letra negra, sin flecha. Clase `.btn-puerta` —NO `.entrar`, que ya es el boton «Ver proyecto» de las fichas y se pisaban—.
- **Movil**: la vitrina de proyectos deja el margen de la pagina a cada lado (`width:calc(100% - 2*var(--margen))`).
- **Estela v4 (2026-10-04): NO ES INTERACTIVA.** Por peticion de Kevin, el scroll, el puntero y las secciones no definen nada de su comportamiento: ya no sigue los titulos, no mueve su corriente con el desplazamiento y no se enciende con la velocidad. Depende solo del tiempo (`(ahora - t0)/1000`) y `desp` va siempre a 0. Quedan dos concesiones que no son de comportamiento: mas tenue en claro, y pausada con la pestaña oculta o con una capa abierta. `desp` sigue existiendo en `assets/seda.js` por si algun dia se quiere guiar. Lo que sigue (v3 y v2) describe versiones donde si respondia al scroll:
- **Estela v3 (UNA sola, la definitiva por ahora)**: Kevin vio las dos estelas y dijo «ahora hay dos»: la referencia lleva una. Queda UNA estela cuya orientacion gira entre horizontal, diagonal y vertical y que recorre la pantalla de borde a borde; `desp` la empuja hacia el titulo. Intensidad base .38 oscuro / .32 claro. Lo que sigue describe la v2, ya sustituida:
- **Estela v2 (dos estelas que barren toda la pantalla)**: tras ver de cerca el reel de referencia, el shader pasa a dos estelas: A casi vertical que recorre el ANCHO, B mas horizontal que recorre el ALTO (y `desp` la empuja hacia el titulo de la seccion). Giran y cruzan con el tiempo (y con el scroll, `scrollY*.0016`). Intensidad base .34 oscuro / .3 claro para no tapar el texto. Ojo: `estela_global`/`seda_dos` son scripts de usar y tirar; el shader final esta en `assets/seda.js`.
- **Boton de la puerta**: aparece a los .6 s (antes a los 3,1 s: «se demora en salir»).
- **PORTADA**: la de la v34, imagen completa a sangre, titular con eco. Sin
  tarjeta, sin panel con perspectiva.
- **LA ESTELA, FONDO DE TODA LA PAGINA**: un lienzo fijo (`#seda-fondo`) detras
  del contenido, que sustituye a las masas de color. Con sentido: (1) la vena
  luminosa se desliza hasta quedar detras del titulo (`.cabeza`) de la seccion
  que se lee; arriba descansa en el centro, detras del logo; (2) el scroll mueve
  su corriente y, segun la velocidad, la enciende; (3) tenue en claro y bajo
  capas abiertas (`body.bloqueado`), pausada con la pestaña oculta, un solo
  fotograma con movimiento reducido. Intensidad base .5 (oscuro) / .42 (claro):
  mas alta competia con el texto de Sobre mi.
- **`assets/seda.js`**: hilos de luz, un fragment shader, funcion pura del
  tiempo; parametro `desp` = desplazamiento vertical de la vena.
- **Eco tipografico** en las letras (`@property --eco`).
- **EL REEL SE QUITO**: seccion, entrada del menu, capa y JS. Menu: Inicio ·
  Proyectos · Sobre mi · Suite · Contacto. Los MP4 viejos `assets/video/reel*.mp4`
  (~15 MB + 1440p) quedaron SIN USO; borrarlos es decision de Kevin. Los reels
  nuevos (v1 de 19 s y v2 de 24,5 s, 9:16) vivían en `Downloads\seda-portafolio\` (el Señor Stick borró la carpeta el 2026-10-16)
  (`reel`, `reel-v2`) fuera del repo.
- **Corregido un fallo previo**: `animationend` subia desde los hijos y retiraba
  la capa de entrada a ~1,4 s (el logo se quedaba en «STIC»).
- **Verificacion**: capturas con el tiempo de las animaciones congelado
  (`getAnimations()` + `currentTime`); es lo unico fiable, el reloj real no deja
  capturar la entrada. Las herramientas estaban en `Downloads\seda-portafolio\herramientas` (borradas el 2026-10-16).
- **Pendiente**: revisar fichas de proyecto y visor sobre el negro; destello
  entre secciones; decidir si el reel nuevo vuelve algun dia (y como).

### v34 — 2026-09-16

Pedido suyo al elegir las mejoras. Y no es un capricho: **la regla 4 de las
reglas de lectura del STICK UI SYSTEM dice «modo claro obligatorio en todas
las apps de la familia»**, y el portafolio llevaba divergiendo ahí desde
siempre.

**NO ES UNA INVERSIÓN.** Un portafolio de visualización tiene una regla propia
que manda sobre el tema —*el render es lo más brillante de la pantalla y todo
lo demás solo lo enmarca*—, así que se aclara el armazón y **se quedan oscuros
en los dos temas** los tres sitios donde el fondo está al servicio de una
imagen y no de la interfaz: **el visor** (mirar una foto de cerca quiere fondo
neutro y oscuro; es lo que hacen Lightroom y Fotos, y no por gusto), **la capa
del reel** y **los velos de las hojas**, que no son interfaz sino un degradado
encima de una fotografía para que el título se lea.

**Primero hubo que hacer sitio.** Había **133 colores escritos a mano** fuera
de las fichas. Se añadieron cinco tokens para los patrones que se repetían
—`--relleno`, `--relleno-alto`, `--filo-alto`, `--halo`, `--brillo-marca`— y
con eso el tema sale de un solo sitio en vez de regla por regla.

**Cinco cosas que solo aparecieron mirando, no razonando:**

1. **El vidrio del teléfono no cambiaba.** Por debajo de 900 px hay un bloque
   que pinta `.vidrio` **a mano** —para ahorrarse el `backdrop-filter`, decisión
   ya tomada— y por eso no pasa por los tokens: las tarjetas de Contacto, el
   banco de la suite y el dock se quedaban gris oscuro sobre una página clara.
   Ese bloque necesita su gemelo en claro.
2. **LOS ICONOS DE LA SUITE SON SILUETAS BLANCAS** —`preparar-suite.py` las
   escribe así— y sobre fondo claro **desaparecen**. Se invierten, y con ellos
   su resplandor. Es el caso simétrico de los logos negros de software
   (Twinmotion, ChatGPT), que se invertían para el fondo oscuro y en claro hay
   que **dejar de** invertir.
3. **El velo de la portada iba siempre hacia la sombra**, así que en claro
   dejaba el titular oscuro sobre un render oscuro. Ahora vela **hacia el
   tema**: oscurece en oscuro, aclara en claro. Y su último 1 % ya usaba
   `--base`, así que el borde de abajo cambiaba de tema y el resto no.
4. **La píldora del dock.** El sistema **espeja la rampa entera** en claro
   —`--color-white` pasa a ser oscuro—, así que allí la píldora es oscura con
   el icono blanco. Aquí eso se consigue con `--contratinta` y
   `--dock-apagado`; con los valores fijos anteriores el icono activo quedaba
   negro sobre píldora negra.
5. **El disco del tema se pegaba al borde izquierdo.** `right:var(--margen)`
   no bastaba porque el bloque de 760 px devuelve `width:calc(100% - 1.4rem)`
   **después**, y la barra volvía a ocupar el ancho entero. Medido: acababa a
   334 px del borde derecho de una pantalla de 390. **El fallo de orden, otra
   vez.**

**Dónde vive el conmutador.** En escritorio, al final de la barra: es el único
control que no lleva a ninguna parte. En el teléfono **la barra se queda
reducida a ese disco** —no cabe en el dock, que es solo navegación y ya son
seis secciones—, que es el patrón de la §6 del sistema para cuando no hay
header donde vivir. La clase la pone un script **en el `head`**, antes del
primer pintado: decidido al final, la página se vería oscura y se aclararía de
golpe. Recuerda la elección y, si nunca se eligió, hace caso al sistema.

**Un peaje que conviene saber:** en claro el velo de la portada lava bastante
el render de abajo, que es donde cae el titular. Es el precio de que un texto
oscuro se lea sobre una fotografía; si molesta, la salida es un titular blanco
con velo oscuro también en claro, y decirlo.

Comprobado en los dos temas, a 390 px con DPR 2 y en escritorio a 1440,
recorriendo la página entera, abriendo un proyecto, el visor y el zoom:
**ninguna petición falla, ninguna imagen queda rota, sin desbordamiento
horizontal y sin errores de consola.**

### v33 — 2026-09-16

Segunda de las mejoras propuestas. **Es un portafolio de VISUALIZACIÓN y hasta
aquí no había manera de acercarse a una imagen.** En un teléfono el render se
veía a 372 px de ancho, y ahí no se aprecia nada de lo que sostiene este
trabajo: la carpintería, el mármol, cómo cae la luz en el interior. Había
deslizamiento y flechas de teclado —comprobado antes de tocar nada—, pero no
zoom.

- **Pellizcar, doble toque y arrastrar** en el teléfono; **doble clic, rueda y
  arrastrar** en el computador. Hasta 4,5 aumentos.
- **Se amplía HACIA UN PUNTO**: lo que está bajo el dedo se queda bajo el
  dedo. Con `transform-origin` en el centro, pasar de una escala a otra
  desplaza cada punto en proporción a su distancia al centro; la fórmula lo
  compensa. Sin eso uno apunta a una ventana y acaba mirando el cielo.
- **AMPLIADA, EL RENDER SE QUEDA CON LA PANTALLA.** El mando se aparta y la
  escena deja de ceñirse a la forma de la imagen para tomar todo el alto:
  medido, la escena pasa de 209 a 754 px y la imagen de 372 a 968 de ancho. La
  cruz de cerrar **no se va nunca** — hay que poder salir.
- **El deslizamiento solo cambia de imagen si NO está ampliada.** Ampliada,
  ese mismo gesto es recorrer la foto. Sin esa distinción, mirar un detalle a
  la izquierda te sacaba a la imagen anterior.
- **El zoom se repone al cambiar de imagen y al cerrar.** Heredarlo abriría la
  siguiente ya ampliada y por un sitio que en ella no significa nada.
- **No se puede arrastrar más allá de lo que sobresale.** Sin acotar, la
  imagen se va de la pantalla y uno se queda mirando un vacío sin saber
  volver.

Dos detalles que si faltan se notan: el zoom va sobre la **imagen** y no sobre
la capa, porque la capa ya anima su propio `transform` en el cruce entre una
foto y la siguiente y serían dos cosas peleando por la misma propiedad; y
mientras se pellizca **se quita la transición**, o la imagen persigue al dedo
en vez de ir pegada a él.

**El recorte va SOLO en el estado ampliado.** Puesto siempre, cortaba el cruce
entre imágenes: la que entra desliza un 7 % y se habría visto cercenada justo
al aparecer. Sin zoom la imagen nunca se sale —lleva `max-width/height:100%`—,
así que ahí no hace falta.

Medido a 390 px: doble toque lleva a 2,6 aumentos con el mando en opacidad 0;
arrastrar mueve 80 px; el pellizco llega al tope de 4,5; el segundo doble
toque devuelve todo a su sitio; y deslizar sin ampliar sigue pasando de imagen
(1/13 → 2/13). En escritorio a 1440: doble clic 2,6, rueda 3,07, doble clic
vuelve a 1. Sin errores de consola.

### v32 — 2026-09-16

Primera de las mejoras propuestas con libertad creativa. **Lo que costaba abrir
el sitio en un teléfono estaba mal medido y mal servido.**

La cifra de «0,59 MB hasta que la página está lista» que había aquí es de
escritorio y de hace seis días. **Medido a 390 px: 2,21 MB con DPR 2 y 2,50 MB
con DPR 3.** De ahí salieron dos fallos, y el segundo no es una optimización
sino un dato falso:

1. **Solo existían dos tallas, 1600 y 2560, ninguna por debajo.** Un teléfono
   de 390 px que necesita 780 se llevaba la de 1600 igual, porque no había
   otra. Los `sizes` estaban bien puestos —eso se comprobó antes de tocar
   nada—; lo que faltaba era la talla.
2. **EL `srcset` MENTÍA.** Declaraba `1600w` y `2560w` para las 97 imágenes
   sin mirar cuánto miden. Y en **13 de ellas el archivo `@2x` tiene los
   MISMOS píxeles que la base y pesa más**: `ruitoque-01` —la portada de Punta
   Ruitoque— son 1536 px en las dos, 347 KB contra 424. Al anunciarla como
   `2560w`, cualquier pantalla densa se llevaba la pesada **sin ganar un solo
   píxel**. Entre las trece, 2 MB regalados.

- **Tercera talla de 900 px** para las 97, y **el mapa de anchos reales lo
  escribe un script** (`preparar-tallas.py`) dentro del `index.html`. A mano se
  desincroniza el día que entre un render; generado, no puede.
- **Una talla que no es más ancha que la anterior deja de ofrecerse.** No se
  borra ningún archivo —eso es decisión de Kevin—, simplemente no se anuncia.

| medido a 390 px | antes | ahora |
|---|---|---|
| DPR 2 | 2,21 MB | **0,86 MB** |
| DPR 3 | 2,50 MB | **2,22 MB** |

El DPR 3 baja menos **y está bien que así sea**: a 390 × 3 pide 1170 px, así
que sigue eligiendo la de 1600 — lo que se ahorra ahí son las trece `@2x` que
no aportaban nada. El DPR 2 es el caso de la gama media, y ahí el sitio pesa
ahora **un 61 % menos**.

Comprobado a 390 px con DPR 2 y 3 y en escritorio a 1440, recorriendo la
página entera, abriendo un proyecto y el visor: **ninguna petición falla,
ninguna imagen queda rota** y no hay errores de consola.

### v31 — 2026-09-16

«Arregla cómo se ven las imágenes desde celular, que el HUD no interrumpa la
vista y que se vea organizado.» Con captura suya del visor abierto, y las dos
cosas eran ciertas.

**Las flechas estaban ENCIMA del render, a media altura.** Existía desde hacía
versiones una regla de móvil que las bajaba (`.visor-nav { bottom:1.2rem;
top:auto }`) y **no hacía nada**: `.visor-nav.prev` lleva **dos** clases y le
gana a `.visor-nav`, que lleva una. **No es el fallo de orden de la v27: es el
otro, el de especificidad**, y por eso no se arregla moviendo la regla de
sitio — hay que apagarla con dos clases.

Y me pasó **dos veces en la misma tanda**: corregido `top` con dos clases,
dejé `margin-top:0` con una, y el `margin-top:-23px` de escritorio siguió
subiendo cada flecha 23 px, otra vez sobre la imagen. Se vio midiendo: el
mando salía de **31 px de alto con botones de 52 dentro**, que es imposible si
todo está en su sitio. La lección práctica: cuando una regla de escritorio
usa dos clases, hay que apagar **todas** sus propiedades con dos clases.

**Y el conjunto estaba desarmado.** Tres piezas repartidas: la imagen a media
altura, las flechas encima de ella y el rótulo suelto mucho más abajo, partido
en dos líneas. Medido: entre el borde de abajo de la imagen y el rótulo había
**286 px de negro**.

- **Las tres piezas del mando se agrupan en un `.visor-hud`.** En escritorio
  ese grupo es `display:contents`, así que no existe para la maqueta y cada
  pieza se coloca donde siempre; en el teléfono se convierte en **una fila
  debajo de la imagen**: flecha · rótulo · flecha.
- **La escena toma la FORMA de la imagen.** El JS le pasa su proporción real
  (`--visor-ar`, de `naturalWidth/naturalHeight`) y la escena deja de ocupar
  todo el alto. Así el mando queda pegado debajo sin tener que medir píxeles
  ni saber nada de la imagen desde el CSS, y con una imagen vertical la escena
  crece sola. El bloque —imagen y mando— se centra entero.
- El rótulo va en una línea con recorte, y centrado en la misma banda que las
  flechas.

Medido a 390, 360 y 320 px: sin solape entre imagen y mando —imagen 281-490,
mando 504-556 a 390—, el mando mide 52 px con las tres piezas alineadas, y el
bloque queda centrado. En escritorio —1440, 1024 y 761— **nada cambia**: el
grupo sigue en `display:contents`, las flechas siguen absolutas al 50 % del
alto y el rótulo abajo. Sin errores de consola.

**Sobre «lo veo igual» del dock:** el despliegue de la v30 terminó a las
14:00:11 UTC, las 9:00 en Colombia, y la captura está sellada a las 9:00. Lo
que se vio era la v29.

### v30 — 2026-09-16

«El dock no es como el del UI system, que debe ser como el de BUDGETS o el de
las demás apps.» Y tenía razón, porque las v28 y v29 se construyeron
interpretando **la bitácora de BUDGETS**, que describe la regla pero no da las
medidas. La fuente es otra:

**El sistema son siete archivos.** `STICK UI SYSTEM/STICK_UI_SYSTEM.md` es solo
el índice; la navegación inferior es la **§8 de `partes/02-shell.md`**, y tiene
una **§8.4 «Equivalente sin React» escrita justo para apps de un solo HTML como
esta**, con su CSS y su JS listos para copiar. El CSS canónico de `.glass-dock`
está en `nucleo/index.css`. Nada de esto se había leído.

**Lo que define la barra NO ES EL COLOR sino una sola PÍLDORA BLANCA que viaja,
y el icono encima va OSCURO.** Eso es lo que la hace reconocible, y es
exactamente lo que faltaba: la v28 puso una píldora de vidrio translúcido con
el icono encendido, que es lo contrario.

Lo que se corrigió, punto por punto contra la tabla de la §8:

| | v28-v29 | §8 |
|---|---|---|
| Píldora | vidrio blanco al 12 % | **`var(--tinta)` sólida** |
| Icono activo | claro sobre vidrio | **`#09090b` sobre la píldora** |
| Icono inactivo | `--debil` | `#a1a1aa` |
| Ancho | `min(100% − 1.4rem, 400px)` | **ceñido al contenido, nunca `max-width`** |
| Icono | 20 px, trazo 1.6 | **16 px, trazo 2.4 fijo en ambos estados** |
| Botón | `flex:1`, alto 44 | **relleno 10 px, 36 × 36** |
| Dock | relleno 5,44 px, sin `gap` | **relleno 6, `gap` 2** |
| `bottom` | 11,2 px | **16 px** |
| Superficie | `.vidrio` | **`.glass-dock`** |
| Con capa abierta | se iba un 140 % abajo | **opacidad 0 + 16 px y sin eventos** |

**El ancho ceñido era el fallo grande.** El sistema lo prohíbe expresamente
—«nunca `w-[92%]` ni `max-w-*`»— porque sin etiquetas el dock **mide lo mismo
en cualquier pantalla**, y eso es justo lo que lo hace idéntico entre las apps.
Estirado al ancho de la ventana dejaba de ser el mismo objeto. Medido ahora:
**240 px a 390, 360, 320 y 700 px**, centrado.

Con seis pestañas aplica la **excepción de la §8.2** y solo esa: relleno
horizontal del botón a 10 px y aire a 2 px. Lo que no cambia nunca es el alto
del objetivo táctil —10 + 16 + 10 = 36 dentro de un dock de 48—, que es lo que
sostiene la regla de accesibilidad.

De la §8.4 se copiaron los **tres detalles que, si faltan, rompen el efecto**:
recolocar en `resize`, salir sin hacer nada si el dock está oculto
(`offsetWidth === 0`, o la píldora nace en el borde izquierdo), y colocar la
primera vez **sin transición**, o vuela desde el borde al cargar.

**Y una cosa que la v29 había acertado sola ya estaba en el sistema.** El
`index.css` canónico también apaga el `backdrop-filter` por debajo de 900 px
—por la misma razón medida aquí— y pinta `.glass-dock` a **`rgba(24,26,33,.94)`
plano**. La v29 había llegado a .96-.97 con un degradado inventado; ahora va el
valor canónico.

**Dos equivalencias, dichas en voz alta** porque el sistema pide reportar toda
divergencia en vez de replicarla en silencio: el corte es **700/701 y no `md`
(768)**, porque es donde en este sitio entra la barra de arriba, que es lo que
allí hace el Sidebar; y el `z-index` es **120 y no 20**, porque aquí la ficha y
el índice están en 260 y 210. El gesto es el mismo; solo cambian los números
contra los que se mide.

Comprobado a 390, 360, 320, 700 y 701 px y en escritorio a 1440 y 1024: dock de
240 px sin desbordamiento, sin texto, los seis `aria-label` y `title` puestos,
píldora en saltos regulares de 38 px, activo `#09090b` contra `#a1a1aa`, nada
bajo el vidrio (las secciones cierran entre 732 y 738 con el dock en 778), con
capa abierta baja 16 px a opacidad 0 y sin eventos, y sin errores de consola.

### v29 — 2026-09-16

«Sigue.» Se recorrió el teléfono pantalla por pantalla —ocho capturas a 390 px,
la página entera— en vez de mirar solo el dock, y salió un fallo que la v28 no
podía ver midiendo holguras.

**EL PÁRRAFO DE SOBRE MÍ SE LEÍA A TRAVÉS DEL DOCK.** La v28 comprobó que nada
quedara debajo del vidrio **al final de cada sección**, y eso era cierto. Lo
que no cubre esa medición es el desplazamiento: mientras se lee, TODO el
contenido pasa por debajo. Y el dock es transparente.

La causa, medida y no supuesta: `.vidrio` va a **.82-.86 de opacidad** y en
móvil el `backdrop-filter` **está apagado a propósito** —decisión ya tomada:
en gama media obliga a recomponer lo de debajo en cada cuadro—. Sin
desenfoque, ese 14-18 % restante deja pasar texto claro sobre fondo oscuro
perfectamente legible. Sobre un render claro pasaba lo simétrico: los iconos
en `--debil` perdían contraste.

**El dock es la única superficie del sitio que flota PERMANENTEMENTE sobre
contenido vivo.** Un panel quieto puede permitirse ser una ventana; este no.
Sube a .96-.97 de pintura y conserva el filo especular, el borde y el
degradado, que es lo que lo hace vidrio.

**No se arregla devolviéndole el `backdrop-filter`**, que era la tentación: es
justo el peor elemento al que devolvérselo, porque está en pantalla durante
todo el desplazamiento. Subir la pintura no cuesta nada.

Medido con el píxel, en las franjas del dock donde no hay icono, contra un
fondo vacío como suelo:

| sobre el párrafo de Sobre mí | media | sangrado |
|---|---|---|
| antes | 37,41 | **+6,66** |
| ahora | 31,09 | **+0,34** |

Y las tres situaciones —fondo vacío, texto y render claro— dan ahora el mismo
número (30,8 / 31,1 / 30,9): el dock se lee igual tenga lo que tenga detrás,
que es lo que se buscaba.

Comprobado sin regresión a 390, 360, 320, 700 y 701 px y en escritorio a 1440
y 1024: sin desbordamiento, sin errores de consola y todo lo de la v28 en su
sitio.

### v28 — 2026-09-16

«Desde celular quita entonces la parte de arriba y que la barra de navegación
sea tal cual la del UI system, debe ser como la de STICK BUDGETS.»

La v27 movió el menú abajo pero dejó la marca arriba, y se inventó un gesto
propio para la activa. Las dos cosas se corrigen leyendo la fuente en vez de
suponer: **la bitácora de STICK BUDGETS tiene una entrada con el título «La
barra de navegación jamás lleva texto»**, del 2026-08-24, y es regla del Señor
Stick para toda la familia.

- **ARRIBA NO QUEDA NADA.** `.barra` entera a `display:none` por debajo de
  700 px. La firma no se pierde: la lleva la portada, el pie y Sobre mí.
- **El dock es solo iconos, en cualquier estado — la sección activa
  incluida.** Eso retira justo lo que hacía la v27, que era lo contrario: la
  activa se ensanchaba y descubría su nombre. Se veía bien y estaba fuera de
  la norma. El nombre va ahora en `aria-label` y `title`, así que el lector
  de pantalla lo anuncia igual y el puntero fino lo muestra — no se pierde
  información, solo deja de ocupar sitio. Y un dock de solo iconos **mide lo
  mismo en cualquier pantalla**, que es lo que lo hace idéntico entre las
  apps.
- **Lo que marca la activa es la píldora que viaja**, que también es de la
  familia: allí `layoutId` de Motion con muelle de .42 s; aquí, sin
  framework, un solo objeto de vidrio con transición de .42 s y `--resorte`,
  que es el mismo rebote corto. Es además el mismo gesto que la gota de la
  barra de escritorio.
- **`translate3d(-50%,0,0)` y no `translateX`**, con `will-change`. El
  componente Z, aunque valga 0, manda el dock a su propia capa de la GPU.
  Sin eso, en Safari de iOS un `position:fixed` con `backdrop-filter` se
  **desprende** durante un scroll rápido y viaja con el contenido: está
  documentado en BUDGETS con captura del Señor Stick, y este dock reúne las
  dos condiciones exactas. No se puede reproducir aquí —es del compositor de
  WebKit— pero se comprobó que no rompe el centrado.
- **Guarda de hover táctil**, también regla de la familia: en el teléfono el
  navegador dispara un hover falso al tocar y el reflejo de `.vidrio` se
  quedaba encendido donde se posó el dedo.

**Dos cosas que solo se vieron mirando la página entera, no el dock:**

1. **«Desplace» cruzaba el vidrio.** Medido a 390, 360 y 320: el aviso iba de
   766 a 822 y el dock de 776 a 833. No se recoloca, se retira en el
   teléfono: es una ayuda de escritorio —ahí nadie duda de que la página se
   desplaza— y su sitio, el centro del borde de abajo, es exactamente donde
   ahora vive la navegación. La firma «Kevin Gil — Bucaramanga» **sí** se
   queda: acaba en 760 y libra el dock por 16 px.
2. **Las secciones reservaban el alto de una barra que ya no está.** El
   `padding-top:calc(var(--barra) + .5rem)` dejaba 68 px vacíos sobre cada
   titular. Baja a 1,1 rem, y la portada se lleva la pantalla entera
   (`padding-top:0`). **Esa regla va DESPUÉS del bloque de 760 px**, no con
   las demás del teléfono: declaran el mismo `padding-top` sobre el mismo
   selector y a igual especificidad gana la última — el mismo tropiezo que
   costó cuatro correcciones en la v27.

**De paso, un fallo que venía de antes: arriba del todo no había ninguna
sección activa.** El vigía no miraba `#inicio`, así que la gota de escritorio
se apagaba en la portada y el dock —que ahora es la única navegación del
teléfono— salía sin píldora justo en lo primero que se ve. `#inicio` entra en
la lista y hay una pasada al cargar, porque sin desplazar no se dispara nada.

Se retiró entero el bloque de `@media (max-width:400px)`: ajustaba el relleno
de `.barra`, escondía el rótulo de la marca y apretaba `.menu a`, y las tres
cosas están ahora en `display:none` desde los 700. Eran reglas muertas.

**Medido a 390, 360 y 320 px** en el marco de 390: barra y menú en `none`,
seis iconos, **ningún texto visible** en el dock y los seis `aria-label` y
`title` puestos; los iconos miden igual (59, 54 y 47 px) y suman menos que el
dock (292,9 sobre 298 en el peor caso); sin desbordamiento horizontal. La
píldora viaja en saltos regulares de 59 px y solo la activa se enciende
(#f7f8fa contra #797d8a). Nada queda debajo del vidrio: las cinco secciones
cierran entre 744 y 751 con el dock en 776. Con una capa abierta el dock se va
a 856 con opacidad 0. El corte es limpio en 700/701, el toque salta de verdad
(0 → 5 446 en Contacto → 844 en Proyectos) y en escritorio —1440, 1024, 760 y
701— no cambia nada salvo que ahora «Inicio» sale resaltado en la portada.

### v27 — 2026-09-16

«El menú para ir rápido a todo se ve raro» — y era literal. **Medido a 390 px:
la barra mide 353 y el menú necesita 368 con sus seis entradas**, así que
CONTACTO se salía por el borde.

**No se había visto porque no se podía ver.** El Chrome headless de esta
máquina no baja de 500 px de ancho, así que todo lo «móvil» se venía midiendo
a 520. La salida fue montar la página **dentro de un `<iframe>` de 390 px**:
ahí dentro las media queries responden al ancho del marco. Desde ahora, lo de
móvil se comprueba así.

- **El menú se muda abajo.** Apretar la tipografía hasta que quepa no era
  salida: a .45 rem deja de leerse. Arriba queda solo la marca —la firma y el
  modo de volver al inicio— y las secciones pasan a una barra de vidrio
  flotante al alcance del pulgar.
- **Es el mismo gesto de la barra de escritorio, no un patrón prestado.**
  Allí una gota de vidrio se desliza bajo el enlace activo; aquí **la gota ES
  el enlace activo**, que se ensancha y descubre su nombre mientras los demás
  se quedan en su icono. Un solo idioma en las dos pantallas.
- **Una sola lista de secciones.** La barra de abajo se escribe desde los
  enlaces de la de arriba, así que añadir o quitar una sección se hace en un
  sitio y las dos quedan iguales por construcción.
- Respeta el hueco de gestos del teléfono con `env(safe-area-inset-bottom)`, y
  se retira con una capa abierta (`body.bloqueado`), que cubren la ventana
  entera.

**TRES FALLOS DE ORDEN EN LA MISMA TANDA**, y los tres del mismo tipo: en CSS,
a igual especificidad decide **quién va después**.

1. La regla que oculta la barra en escritorio se escribió **antes** que la que
   la dibuja, así que no ganaba: la barra del teléfono salía también en el
   computador.
2. El `padding-bottom` que le hace sitio se puso arriba del todo; la regla base
   de `.seccion-cuerpo` escribe `padding` en abreviado y lo borraba.
3. Movido detrás de la base, **seguía sin aplicarse**: hay una tercera regla,
   en el bloque de móvil, que vuelve a fijar ese padding. La holgura tuvo que
   ir ahí. Medido antes y después: lo último de Proyectos, Reel, Sobre mí y la
   Suite terminaba a 828 px con la barra en 780 — debajo del vidrio. Ahora
   cierran en 771, 771, 745 y 744.
4. Y uno más de lo mismo en la suite: `.banco-fondo.inicial` declara su propio
   `display:grid` y le ganaba al `display:none` de `.banco-fondo`, así que en
   el teléfono la letra gigante de ATLAS seguía saliendo encima del texto.

**Verificado a 390, 360 y 320 px**: la barra cabe con cualquier etiqueta
desplegada —medida una por una—, no hay desbordamiento horizontal, el toque
salta de verdad (de 2 780 a 5 411 al tocar Contacto) y el corte entre las dos
barras es limpio en 700/701.

**Ojo con el `scroll` en headless**: no se dispara en un desplazamiento
programático, así que el resalte de la sección activa sale siempre «ninguno» al
medirlo aquí. **No es un fallo del sitio** — la v26 ya publicada se comporta
igual. Para verlo hay que forzar la clase a mano.

### v26 — 2026-09-16

- **ASSETS y BUDGETS ya tienen sus partes**, y salieron de sus propias
  bitácoras, no de una suposición. ASSETS declara sus cuatro pestañas en la
  estructura de componentes —Resumen, Inversiones, Depósitos, Ganancias— y de
  BUDGETS su bitácora nombra Movimientos, Cuentas, Categorías y Metas. De cada
  una entran las tres que dicen algo: el resumen o el inicio no cuentan,
  porque son el tablero y no una función.
- **Y con eso se cerró un fallo que aún no se había visto.** Con dos apps sin
  fichas, el banco **cambiaba de alto cada 7 s en el teléfono** —ahí no tiene
  `min-height` que lo absorba— y la página daba un salto al pasar de app.
  Ahora las siete tienen la misma forma de contenido. Medido apagando y
  encendiendo cada una con esperas reales entre medición y medición: **216 px
  en escritorio y 299 en móvil, idéntico en las siete**.

  Si algún día una app se queda sin `partes`, el salto vuelve. La salida
  entonces es ponerle `min-height` al banco en móvil, no quitarle las fichas
  a las demás.

### v25 — 2026-09-16

- **LA ENTRADA SE CORTABA A SI MISMA.** El Señor Stick: «hace la animación, se
  corta y se ve la página, que sea un poco más homogénea». La causa, medida:
  la capa de bienvenida empezaba a disolverse **a los 2,75 s, con el barrido
  especular todavía a mitad** —termina a los 3,05—, así que la marca se iba
  antes de acabar su propio gesto.

  La línea de tiempo, ahora, leída del navegador y no supuesta:

  | | entra | sale |
  |---|---|---|
  | flecha | 0,12 | 1,37 |
  | STICK | 0,50 | 1,50 |
  | INDUSTRIES | 1,05 | 1,90 |
  | brillo | 1,55 | **3,05** |
  | logo y capa | **3,30** | 4,85 |
  | titular de portada | 3,90 | 4,44 |

  Tres cosas la vuelven homogénea: el brillo **termina** antes de que empiece
  la salida, hay **un cuarto de segundo de respiro** con el logo completo y
  quieto, y el titular de la portada **arranca con la capa aún puesta**, así
  que no hay ni un instante de pantalla vacía esperando. La disolución además
  pasa de 1,1 a 1,55 s, y el logo no se apaga: **se aleja y se desenfoca**.
  Apagarse se lee como que algo se apagó; alejarse, como que la página viene
  hacia delante.

  El plazo de seguridad que retira la capa si su animación no llega a correr
  sube de 5 000 a 6 400 ms, que es lo que ahora dura la coreografía más margen.
- **El paso de la suite, de 5 a 7 s**, por petición suya. Se cambia en dos
  sitios y hay que cambiarlos juntos: el `setInterval` y la duración de
  `avanzaHilo`. Un hilo que llena antes o después de que pase la app delata
  el desajuste.

### v24 — 2026-09-16

«Ahora sí se ve mejor, ve mejorándolo.» Dos cosas flojas de la v23:

- **El banco era grande y decía poco.** Un nombre y una línea dejaban el panel
  sostenido por el tamaño y no por el contenido. Ahora cada app lleva sus
  **partes** en fichas de mono: lo que resuelve HOY, sacado de su propio
  README y no de su hoja de ruta. De ATLAS entran los módulos operativos y no
  los siete pendientes; de QUANTITY, los tres capítulos disponibles y no los
  tres por hacer. Una lista de funciones que no existen es de las cosas que un
  ingeniero desmonta en dos segundos.
  **ASSETS y BUDGETS van sin partes a propósito**: sus bitácoras no detallan
  secciones y aquí no se inventan.
- **Que se pasara sola sorprendía.** El contenido cambiaba sin aviso y parecía
  un fallo. Cada tecla lleva ahora un **hilo de avance** que se dibuja durante
  los 5 s; al parar el reloj, desaparece. Así se lee que va a pasar y se
  entiende que detenerlo está a un dedo.
  Detalle que costó: una animación CSS **no se rearranca** porque cambie un
  atributo del padre — hay que reponer el nodo para que el navegador la tome
  por nueva.
- Las teclas en reposo suben de opacidad (.55 → .72): con el hilo marcando la
  activa, ya no hace falta apagar tanto las demás.
- El relleno inferior de la tecla va aparte y más holgado: con el relleno
  parejo, el hilo se montaba sobre el rótulo en pantallas pequeñas.

Medido a 1440, 1024 y 540 px: sin desbordes ni scroll horizontal, siete hilos
y las fichas de la app abierta.

### v23 — 2026-09-16

Tres intentos de rejilla y los tres se leyeron vacíos. El Señor Stick, sobre
las tres alternativas que se le propusieron: «no me gusta ninguna, innova».

**El fallo no era la medida.** Cuadrados de 176 px (v20), tarjetas de vidrio
de 214 (v21), las mismas apretadas a 166 con el icono a 74 (v22): siete piezas
pequeñas repartidas por un lienzo grande **siempre** dejan más fondo que
contenido. Cambiar los números solo movía el vacío de sitio.

- **Manda UNA sola pieza.** Un banco a lo ancho con la app abierta —su icono a
  tamaño de marca, su nombre grande y lo que resuelve— y debajo una tira con
  las siete para cambiarla. El hueco desaparece porque ya no hay que repartir.
- **Y SE MUEVE SOLA.** Pasa de app cada 5 s. Se para en cuanto alguien la toca
  o la enfoca con el teclado —a quien ya está leyendo una no se le cambia
  debajo—, no arranca con `prefers-reduced-motion`, y **no corre mientras la
  sección no se ve**: girar en balde cuesta un repintado cada 5 s por nada.
- **La marca a sangre por la derecha.** Con el icono y el texto a la
  izquierda, la mitad derecha del banco se quedaba vacía: el mismo fallo de
  las rejillas, en pequeño. Se llena con el propio dibujo de la app, enorme,
  saliéndose del panel y al 7 % de opacidad. Cambia con cada app. Apilado, en
  el teléfono, se apaga: ahí no hay lado derecho que llenar y se cruzaba con
  el texto.
- **Las de obra se marcan con un punto en su tecla**, no haciéndolas más
  grandes. Es lo único que las distingue en la tira.
- Es un `tablist` de verdad: las flechas lo recorren y cada tecla es un
  `button`, así que funciona con teclado.

Medido a 1440, 1024 y 540 px: sin desbordes ni scroll horizontal, siete
teclas y seis iconos cargados — ATLAS va con su letra, que es lo correcto.

### v22 — 2026-09-16

La v21 arregló el material pero no la proporción. El Señor Stick: «no me gusta
que se vea tan grande la tarjeta, la app pequeña; dame una vista que se vea
viva, llena, no vacía».

- **No sobraba espacio en la sección: sobraba DENTRO de cada pieza.** Un icono
  de 54 px en una tarjeta de 214 deja aire por todas partes por bonita que sea
  la tarjeta. La tarjeta baja a ~166 px de alto y el icono sube a 74: ahora el
  contenido la llena.
- **Fuera la pastilla del icono.** La v21 lo metió en un cuadradito de 54 px
  copiando los accesos de Contacto — pero ahí el icono es un glifo de
  interfaz, y este es la MARCA de la app y tiene que mandar. Además
  contradecía una decisión ya tomada para los logos de software: *el
  resplandor sale de `drop-shadow` sobre el PNG, así que toma la silueta del
  logo y no la de un contenedor*. A 74 px se sostiene solo.
- **Se quitó el alto reservado de la descripción.** Estaba para que una
  descripción de una línea no dejara su tarjeta más baja que las de dos, pero
  **la rejilla ya estira todas las de una fila a la misma altura**. Lo único
  que hacía era dejar una línea vacía en cada tarjeta de la fila de arriba,
  donde todas caben en una.

Medido a 1440, 1024 y 560 px: sin desbordes ni scroll horizontal. Tarjeta
425×189 e icono 74 en escritorio; 245×173 e icono 58 en estrecho.

### v21 — 2026-09-16

El Señor Stick vio la v20 publicada: «no me gusta como se ve, se siente vacío
o muerto ese espacio… las tarjetas tampoco me encantan, trata de ir con el
STICK UI SYSTEM que se supone que está ese portafolio con ese estilo». Las
dos cosas eran ciertas y tenían la misma causa.

- **La v20 se inventó un panel en vez de usar `.vidrio`.** Un borde de una
  opacidad y un fondo liso: sin filo especular, sin el desenfoque de detrás y
  sin el reflejo que sigue al cursor. El sistema ya tenía el componente
  resuelto en los cuatro accesos de Contacto. Ahora cada tarjeta lleva
  `.vidrio`, con el mismo radio de 26 px y la misma altura — y el reflejo y
  el respaldo de móvil salen gratis, porque el `pointermove` y la regla que
  apaga el `backdrop-filter` ya apuntaban a `.vidrio`.
- **El vacío era de anchura, no de contenido.** Siete cuadrados de 176 px
  pegados al margen izquierdo dejaban medio lienzo muerto. Ahora son dos
  filas a sangre —tres arriba, cuatro abajo— que llenan de borde a borde. Las
  de obra salen más anchas porque son tres repartiéndose lo que abajo se
  reparten cuatro; **la altura es la misma en las siete**, que es lo que
  había que respetar.
- **La entrada se mudó DENTRO de la cabecera**, a la derecha del titular.
  `.cabeza` es un flex con `space-between` y `align-items:flex-end`: está
  hecha para llevar algo ahí. Debajo del título dejaba vacía la mitad
  superior de la sección.
- **`.pie` YA ERA la clase del pie de página.** Reusar el nombre para el
  bloque de texto de la tarjeta le metía un `border-top` —una línea cruzando
  cada tarjeta—, le pasaba el texto a monoespaciada y la estiraba de 232 a
  **332 px**. Se llama `.app-pie`. Comprobado que `.val`, `.que` y `.rot` no
  chocan con nada.
- **Centrado en vez de `space-between`.** Los accesos de Contacto solo llevan
  icono y rótulo, así que separarlos contra los extremos los equilibra; estas
  llevan tres líneas y el mismo reparto dejaba un hueco muerto en mitad de la
  tarjeta.
- **El icono va en su propia pastilla** de 54 px, como el de los accesos.
  Suelto, la silueta flotaba y la tarjeta se leía a medio terminar.
- **Cada app trae su plataforma en mono**, que es lo que pide el sistema para
  el dato técnico. No es relleno: ATLAS es la única de escritorio y esa
  diferencia importa — se instala, no se abre.
- **Estrecho, las dos filas se funden en una** con `display:contents`. Con
  `3 + 4` en dos columnas, QUANTITY quedaba sola y con un hueco al lado a
  mitad de la lista.

Medido: sin desbordes ni scroll horizontal a 1440, 1024 y 560 px.

### v20 — 2026-09-15

El Señor Stick vio la v19.3 publicada y pidió lo contrario de lo que había
pedido el día antes: «una sección que se llame la Stick Suite donde las apps
se vean con más protagonismo, en tarjetas cuadradas… las otras apps resáltalas
todas iguales pero las 3 principales primero, con un efecto de brillo».

- **Sección propia, con entrada en el menú.** Sale de dentro de Sobre mí y
  pasa a ser `#suite`, entre Sobre mí y Contacto. Ese orden es deliberado:
  primero el trabajo, luego quién lo hace, y entonces las herramientas que se
  escribió para hacerlo. Puesta antes se leería como un catálogo de software.
- **Las siete miden IGUAL, en tarjeta cuadrada** (`aspect-ratio:1`). La v19.3
  tenía dos pesos —tarjeta contra tira— y eso decía que cuatro de ellas
  importaban menos. Ahora lo único que separa a las de obra es **el orden y el
  brillo**: se leen primero y se encienden, pero ninguna se encoge.
- **El brillo son tres capas que no cambian el tamaño**: halo radial detrás
  del icono, filo más claro, y un `box-shadow` que respira cada 6,5 s. Se hace
  con `box-shadow` y un pseudoelemento y **no** con `filter` sobre la tarjeta,
  porque el filtro emborronaría también el texto.
- **Flex y no rejilla.** Con cuatro columnas y siete piezas sobraba una celda.
  Con `flex-wrap`, las dos filas —tres arriba, cuatro abajo— arrancan del
  mismo borde y no hay hueco. El corte que las separa es un elemento de verdad
  (`.suite-corte`), porque un `::after` no puede ser hijo flex; por debajo de
  700 px se apaga, que ahí caben dos por fila y forzarlo dejaría una colgando.
- **TODO A LA IZQUIERDA, como el titular.** La primera versión centró la
  entrada y las tarjetas mientras la cabecera de la sección seguía a la
  izquierda —como en todas las demás—, y el bloque quedaba colgando de un
  título que no lo sostenía: el «La STICK SUITE.» en el margen y las siete
  tarjetas flotando en mitad de la página. Se ve en cuanto se mira la sección
  entera, y no se veía mirando solo la rejilla.
- **La descripción reserva dos líneas aunque ocupe una.** La tarjeta centra su
  contenido, así que «Finanzas personales.» subía menos y dejaba su icono y su
  nombre 7 px por debajo de los vecinos. Medido y corregido con `min-height`.
- El menú pasa de cinco entradas a seis. Medido: a 520 px la marca son 121 px
  y el menú 307, sobre 481 disponibles — cabe sin desbordar.

**Ojo al medir con pantallazos en este contenedor:** el Chrome headless captura
**antes de que los WebP de los iconos decodifiquen**, y la sección sale con las
tarjetas vacías. Pasó tres veces y las tres eran falsa alarma — medidos, los
`<img>` daban `naturalWidth` 512 y `complete:true`. Para ver la sección de
verdad hay que incrustar los iconos como `data:` URI en una copia de prueba.

### v19.4 — 2026-09-14 (cuadre del PC con la sesión remota)

Ese día se trabajó por dos lados sin verse: la sesión remota subió la v19.2
(textos) y la v19.3 (suite) a la rama `claude/perfil-profesional-arquitectura-00ml0t`,
y en el PC se hizo en `main` otro commit rotulado también «v19.2»: el sufijo
`?v=4.1` en las rutas del reel y su póster para saltar la caché del navegador.
Se fusionó la rama en `main` sin conflictos; **ese arreglo de caché es la
v19.4** aunque su commit diga v19.2 (el historial publicado no se reescribe).

- **Los tres iconos que faltaban ya están**: `preparar-suite.py` corrido en el
  PC escribió los seis; los tres recuperados de Drive salieron idénticos byte a
  byte. Verificado con captura: ATLAS con su «A», AROS y QUANTITY arriba, y la
  tira de cuatro al 70 %.
- **Hoja de vida reimpresa con Century Gothic**, con 4.3 y el perfil nuevo. Salía
  en **dos hojas**: el curso de la UIS a su nombre completo ocupa tres renglones
  y la columna de Formación creció ~11 mm, lo justo para echar el pie a una
  segunda hoja. Se bajó el margen entre renglones de 2,4 a 1,8 mm y el del pie
  de 5 a 3 mm; vuelve a una hoja, comprobado contando páginas del PDF.

### v19.3 — 2026-09-14

Las apps vuelven, pero no como en la v19. Pedido del Señor Stick: «que sea
muy sutil, y solo para mostrar que yo he creado esas aplicaciones».

- **Van en Sobre mí, debajo del flujo**, no en sección propia ni en el menú.
  Sostienen una frase de la biografía —«desarrollo aplicaciones y
  herramientas propias»— y ese es todo el peso que piden.
- **Tarjeta = icono, nombre y una línea.** Sin capturas, sin enlaces, sin
  botón. La v19 ponía fichas con pantallazos de 30 KB y desenfocaba un
  portafolio de ingeniería civil.
- **Dos pesos.** ATLAS, AROS y QUANTITY abren en un renglón de tres tarjetas
  porque son las de obra; PROJECTS, ASSETS, BUDGETS y FIT van debajo en una
  tira al 70 % de opacidad que se enciende al pasar por encima.
- **El resplandor es blanco para todas.** Los logos de software de arriba
  llevan el color de cada marca porque ese color existe. Inventarle uno a
  cada app propia sería decorar con algo que no es cierto.
- **Si falta el icono, va la inicial.** Las seis declaran su ruta en
  `assets/suite/` aunque el archivo no esté, y un `onerror` las deja en su
  letra mientras tanto. ATLAS es el único con `null` de verdad: no tiene
  icono dibujado, así que su «A» no es un respaldo sino lo definitivo.

*(Resuelto en la v19.4.)* **Faltaban tres iconos: `quantity`, `budgets` y `fit`.** Los `LOGO.png` de
origen viven en el computador de Kevin (`01. STICK SUITE`), no en el
repositorio. Se recuperaron de Drive los de AROS, PROJECTS y ASSETS y se
procesaron con los mismos parámetros del script; los otros tres no se
pudieron traer íntegros desde aquí. **Se arreglan con un comando:**

```powershell
python herramientas/preparar-suite.py
```

Escribe los seis en `assets/suite/` y las tarjetas los toman solas — el
`index.html` ya apunta a esas rutas y no hay que tocar una línea.

### v19.2 — 2026-09-14

Llegó el prompt de los textos que la v19.1 dejó pendientes. Van tal cual los
escribió, y el trayecto se corrigió hito por hito.

- **La biografía es la suya, palabra por palabra.** Cuatro párrafos que abren
  con «Diseño para construir, no solo para impresionar». Sale la versión
  anterior entera, y con ella la frase del noveno semestre y la de las visitas
  a obra: lo que dice de sí mismo lo dice él.
- **El promedio sube a 4.3**, en el sitio y en la hoja de vida.
- **El curso de la UIS lleva el nombre del certificado.** Se leyó el propio
  diploma (`02. CERTIFICADOS/Kevin_Gil - ASCEIC - Curso_Revit - 2025.pdf`, en
  su Drive): «Curso de Modelado BIM y Gestión de la Construcción a través de
  Autodesk REVIT», de la **Asociación Centro de Estudios de Ingeniería Civil
  UIS**, 50 horas. El nombre del sitio era una paráfrasis.
- **Dos años corregidos, y el orden con ellos.** El certificado está expedido
  el 18 de septiembre de **2025**, no 2026; y su propia hoja de vida fecha el
  congreso XOpen en 2025. Los dos hitos pasan a 2025 y el curso se coloca
  después del congreso, como en la hoja de vida. La rueda dice que va en orden
  cronológico: con un 2026 delante de un 2025 dejaba de ser cierto.
- **Un hito puede no llevar descripción.** «Representante estudiantil» se queda
  solo con el título, por decisión suya. La rueda y la hoja de vida imprimían
  `<p>${detalle}</p>` sin mirar: con `detalle:null` habrían escrito la palabra
  **null** en la página. Las dos plantillas ahora lo comprueban.
- **XOpen, VISUAL y STICK**, reescritos: el congreso dice que participó en la
  competencia de puentes y nada más; VISUAL es estudio propio de render y
  modelado, sin la nota de su cierre; y STICK INDUSTRIES se presenta como la
  marca personal con la que continúa ese trabajo.
- **ATLAS entra en el hito de Estructuras por la razón, no de adorno**: la
  especialización es para poder ampliar el cálculo que la aplicación automatiza
  y responder por sus resultados.

*(Resuelto en la v19.4.)* **La hoja de vida en PDF hay que reimprimirla en el computador de Kevin**
(`node herramientas/preparar-cv.mjs`). Aquí no está instalada Century Gothic,
que es la tipografía de la marca, así que lo impreso desde este contenedor sale
con otra letra y con otra paginación —el PDF **sin tocar** también salía a dos
hojas—. El `compartir/kevin-gil-cv.pdf` del repositorio sigue siendo el
anterior: dice 4.2 y lleva el perfil viejo hasta que se vuelva a correr. El
párrafo de perfil nuevo es 31 caracteres **más corto** que el que sustituye,
así que la hoja única no debería estar en riesgo, pero conviene mirarlo.

### Purga del historial — 2026-09-13

Autorizada por el Señor Stick. Con `git filter-repo` se reescribieron los 46
commits conservando **solo las rutas que existen hoy**: salen del historial
las 300 rutas borradas en algún momento —los recorridos, los fotogramas de
«proceso», las familias de renders sin proyecto, `coincafex-07/08`, las
capturas de las apps y la tarjeta `kevin-gil.vcf` con el teléfono en claro—,
y además las **ocho versiones anteriores del reel** que seguían guardadas bajo
el mismo nombre. El árbol del último commit quedó idéntico (mismo hash) y
cambiaron los hashes de todos los commits; cualquier otro clon del repositorio
queda desfasado y hay que volver a clonarlo.

Respaldo previo completo en `C:\Users\kevin\Downloads\respaldo-portafolio-git\portafolio-antes-de-purga.bundle` (333 MB, verificado). Se restaura con
`git clone` sobre ese archivo.

### v19.1 — 2026-09-13

- **La sección Herramientas sale del sitio**, por decisión del Señor Stick:
  la va a replantear con un prompt propio. Se quitaron su HTML, CSS, JS, el
  enlace del menú y los iconos. **Se conserva `herramientas/preparar-suite.py`**,
  que regenera los seis iconos desde los `LOGO.png` de cada app en un segundo.
  La frase de la bio que remitía a «la sección anterior» también sale.
- **Los textos quedan como están** hasta que llegue su prompt para ellos.
- **Peso muerto borrado** (el sitio pasa de 163 a ~89 MB): los seis
  recorridos con sus pósters, las familias de renders que ningún proyecto
  usaba (`cocina-comedor`, `estudio-solar`, `snacks`), `coincafex-07` (una
  lámina, no un render) y `coincafex-08` (nombre del cliente), más las cinco
  reglas `.ficha-recorrido` y un encabezado CSS huérfano.
  **Siguen en el historial de git**: quien tenga la URL de un commit viejo
  puede verlos. Sacarlos de ahí exige reescribir el historial y forzar el
  push — no se ha hecho.
- **El reel, en dos calidades.** El master 16:9 ahora es 2560×1440 con
  fotogramas JPEG al 100 %. El sitio sirve `reel-1440.mp4` a pantallas que
  pintan 1700 px o más y `reel.mp4` (1080p) al resto; si la de 1440p falla,
  cae sola a la otra. Detalle en la decisión 25 del proyecto de video.

### v19 — la revisión del 2026-09-12

El Señor Stick rechazó la v18 entera: «Terrible todo, el video mal hecho,
menos organizado, los textos tmb genericos, lo de las apps quiero ver los
logos mejor». Las tres cosas eran ciertas y se arreglaron así:

- **Las apps se ven por su logo, no por una captura.** Cada una guarda su
  `LOGO.png` a 2000×2000 —icono blanco sobre gris 31— y `preparar-suite.py` lo
  recorta al contenido, le calcula el alfa y lo deja en WebP de 2-9 KB. Antes
  la sección mostraba tres capturas de pantalla de 30 KB donde el logo no
  aparecía por ningún lado.
- **Los iconos se igualan por ÁREA, no por lado.** Normalizando por el lado
  mayor, la mancuerna de FIT —que es 2,2 veces más ancha que alta— quedaba con
  menos de la mitad de altura que el resto y desaparecía en la rejilla.
- **Son siete apps, no tres.** Cuatro de obra con ficha completa (ATLAS, AROS,
  QUANTITY, PROJECTS) y tres de fuera en una tira compacta (BUDGETS, ASSETS,
  FIT). ATLAS va con su inicial hasta que tenga icono.
- **Los textos pierden el tic.** El problema no era cliché frase a frase: era
  que **todos** cerraban con una sentencia ingeniosa — «Medir en el sitio lo
  que otro dibujó en el escritorio», «Revit como herramienta de coordinación,
  no de dibujo», «Lo que hoy resuelvo con tablas, entenderlo desde donde
  sale». Diez hitos, diez aforismos. Cuando todo suena a frase de autor, nada
  informa. Reescritos la bio, seis hitos del trayecto, las tres etapas del
  flujo y el título de la sección.
- **El reel, rehecho entero** (V4, 44 s). Los seis defectos y su arreglo están
  en el `CLAUDE.md` del proyecto de video.
- **`coincafex-08` fuera de la galería**: lleva quemado el nombre propio del
  cliente bajo el logo del local. El archivo sigue en el repositorio aunque ya
  no se enlaza — ver pendientes. El archivo total del sitio pasa de 97 a **96
  imágenes**, y la cifra se recalcula sola porque se cuenta del catálogo.
- **Tres reglas CSS muertas corregidas**: `.util h3`, `.util p` y
  `.suite.visible .util:nth-child(3)` habían quedado con el nombre viejo tras
  un renombrado, así que no aplicaban a nada.
- **`servir.py`**, el servidor local con soporte de Range. Existía en la
  sesión anterior pero se había quedado fuera del repositorio, y sin él ningún
  `<video>` reproduce en local.

Lo que trae la v18 sobre la v16.4:

- **Los seis recorridos salen de las fichas.** Todos llevaban quemada la
  marca de BELVAL o la de VISUAL 3D STUDIO, y los de La Punta iban rotulados
  con nombres propios de los clientes.
- **El teléfono y el correo dejan de estar en claro** en el HTML, y la tarjeta
  `.vcf` se arma en el navegador en vez de vivir como archivo en el repo.
- **El reel**, sección propia entre Proyectos y Sobre mí: **45 s** con los
  cinco proyectos, cada uno abierto por su cartela y con una cifra
  sobreimpresa (rehecho en la v19), y doce imágenes armándose en mosaico antes del cierre. Con
  música compuesta sobre el propio corte.
- **Herramientas**, sección nueva: las tres apps de la suite que resuelven
  obra, con capturas reales de cada una corriendo.
- **Logo actualizado** en todo: barra, entrada, favicon, imagen de compartir,
  hoja de vida y las dos piezas del reel.
- **Una página de compartir por proyecto** (`p/<slug>/`), con su propio título
  e imagen: pegar el enlace de un proyecto en WhatsApp ya no muestra la tarjeta
  del sitio entero, sino esa casa.
- **Botón Compartir** en la ficha de cada proyecto.
- **Hoja de vida en PDF**, una hoja, generada desde los datos del propio sitio.
- **Cifras del archivo** en Sobre mí, contadas del catálogo, no escritas a mano.
- **`sitemap.xml`, `robots.txt` y datos estructurados** (`schema.org`): antes un
  buscador solo veía la portada y no sabía de quién era el sitio.
- Corregido un fallo que dejaba la capa de bienvenida **tragándose todos los
  clics** si su animación no llegaba a correr.
- El **logo de STICK INDUSTRIES vectorizado** desde su único PNG de origen,
  y usado como marca del sitio: barra, entrada, favicon e imagen de compartir.
- La **entrada dibuja el logo** en vez de escribir la palabra con la
  tipografía del sitio.
- **VISUAL 3D STUDIO retirado** de portada y contacto. Se conserva en el
  trayecto de Sobre mí, que es donde es cierto: cerró en agosto de 2026.
- **Imagen de compartir propia** (`og:image`) — antes el enlace pegado en
  WhatsApp salía sin marca.
- **Tarjeta de contacto** (`.vcf`) como cuarto acceso de Contacto.

Pendientes:
1. ~~Correr `preparar-suite.py` y `preparar-cv.mjs` en el computador de
   Kevin~~ — hecho en la v19.4: los seis iconos están y el CV cabe en una hoja.
2. Verificar en un **teléfono real** (lo automatizado cubre el encuadre, no
   el tacto ni el rendimiento en gama media).
3. **Copias en caché de GitHub.** El historial se purgó el 2026-09-13 (ver
   abajo), pero GitHub sigue sirviendo los commits viejos a quien tenga su
   hash exacto, hasta que su recolector los elimine. Para forzarlo hay que
   pedirlo a GitHub Support citando los hashes, o borrar y recrear el
   repositorio.
4. La hoja de vida en PDF **sí** lleva el teléfono y el correo en claro, y
   vive en un repositorio público. Es su función —una hoja de vida sin
   teléfono no sirve—, pero conviene saberlo.

Lo que más subiría el nivel, y depende de material de Kevin:
**fotos de obra construida en el mismo encuadre del render.**

## Arquitectura

Un solo `index.html` autónomo: HTML, CSS y JavaScript en el mismo archivo,
sin dependencias ni framework.

```
PORTAFOLIO/
├── index.html                   el sitio completo
├── CLAUDE.md                    este archivo
├── propuestas/                  variantes que se compararon y se descartaron
├── fuentes/                     material pesado de origen (fuera del repo)
│   └── logos-originales/        los 11 PNG de partida de los logos
├── p/<slug>/                    una página de compartir por proyecto (generada)
├── compartir/                   tarjeta .vcf, QR, hoja de vida y reel vertical
├── assets/
│   ├── marca/                   logo, isotipo, favicons e imagen de compartir
│   ├── suite/                   iconos de las apps (los escribe preparar-suite.py)
│   ├── logos/                   logos de software y escudos de formación
│   ├── renders/                 imágenes en 1600 y 2560 px
│   ├── video/                   6 recorridos, el reel y sus fotogramas de portada
│   ├── producto/                4 WebP (`pindi-*`) que NO enlaza nadie — ver abiertas
│   ├── datos/tierra.json        silueta de continentes para el globo (13 KB)
│   └── paletas.json             color dominante por proyecto
└── herramientas/
    ├── vectorizar-logo.py       traza el logo desde su PNG y escribe el SVG
    ├── preparar-marca.py        deriva isotipo y favicons del SVG maestro
    ├── preparar-og.py           compone las imágenes de compartir 1200x630
    ├── preparar-enlaces.mjs     escribe p/<slug>/ desde el catálogo
    ├── preparar-cv.mjs          imprime la hoja de vida en PDF
    ├── preparar-suite.py        iconos de las apps desde sus LOGO.png
    ├── preparar-tallas.py       tercera talla + mapa de anchos reales
    ├── servir.py                servidor local con Range (sin el, ningun video)
    ├── optimizar-imagenes.ps1   extrae y convierte los renders del archivo
    ├── optimizar-videos.ps1     comprime los recorridos
    ├── extraer-paletas.ps1      saca el color dominante de cada portada
    └── preparar-tierra.py       adelgaza el GeoJSON de Natural Earth
```

### La marca

**Desde el 2026-12-18 la marca sale de la identidad v1.1 de la carpeta madre
`99. MARCA`** (su `CLAUDE.md` manda): logo redibujado limpio, isotipo = la flecha
entera, favicon = flecha blanca sobre loseta Grafito STICK `#1E1F1F`. Dos pasos:

```powershell
python herramientas/preparar-marca.py     # 99. MARCA -> logo maestro, isotipo, favicons y el logo incrustado de index.html
python herramientas/preparar-og.py        # SVG + render -> og.jpg
```

`vectorizar-logo.py` queda solo como historia (trazaba el PNG viejo; ya no se
corre). Lo que sigue sobre el corte del isotipo y el favicon de cola cortada es
de la marca anterior.

| Archivo | Qué es | Dónde se usa |
|---|---|---|
| `stick-industries.svg` | logotipo completo, 9 KB, tres partes con `id` | entrada del sitio |
| `isotipo.svg` | la flecha sola, en `currentColor` | barra |
| `isotipo-claro.svg` | la misma con el color escrito | escudo del trayecto |
| `favicon.svg` + `favicon-32/180/512.png` | isotipo sobre tarjeta grafito | pestaña, iOS, PWA |
| `og.jpg` | render + logo + firma, 1200x630 | enlace compartido |
| `v3s.png` | el cubo de VISUAL 3D STUDIO | escudo de ese hito |

El SVG del logotipo va **incrustado en el HTML**, no como `<img>`: la entrada
anima la flecha, STICK e INDUSTRIES por separado, y desde un `<img>` el
interior del SVG es inalcanzable para el CSS. Si el logo cambia, se re-ejecuta
`vectorizar-logo.py` y se vuelve a pegar el `d=` de cada parte —y el `viewBox`—
en `index.html`, y lo mismo en las dos piezas del reel.

**El isotipo se corta por una FRACCIÓN del ancho, no por un píxel fijo.** Con
el corte en píxeles, la actualización del logo lo habría partido por otro
sitio; con la fracción, sale igual aunque cambien las proporciones.

### Recorrido

Todo se recorre desplazando. El menú salta con un desplazamiento animado.

1. **Inicio** — render de fachada a pantalla completa y la palabra
   **PORTAFOLIO** en sólido, con las letras asentándose una a una y un
   brillo que las recorre al final. El botón *Inicio* sube a la portada
   con el mismo desplazamiento animado que el resto del menú.
2. **Proyectos** — cuatro hojas verticales a sangre, de borde a borde de la
   ventana. Botón *Ver todos los proyectos* → índice con filtros por grupo.
   El visor **amplía**: pellizco y doble toque en el teléfono, doble clic y
   rueda en el computador. Al ampliar, el mando se aparta y el render se queda
   con la pantalla entera.
3. **El reel** — un cartel a lo ancho con el fotograma más vendedor; al
   pulsarlo, el video se abre en una capa **y arranca con sonido**. El
   `<video>` **no existe** hasta ese momento: lo crea el JS y lo destruye al
   cerrar.
4. **Sobre mí** — biografía; el trayecto como **rueda** —el hito del centro
   va entero, con luz propia, y los vecinos se reducen según su distancia—;
   y las herramientas **por etapa**: Modelo, Representación, Apoyo.
5. **La STICK SUITE** — un banco a lo ancho con una aplicación abierta y una
   tira de siete teclas que lo cambia. Pasa sola cada 7 s y se para al
   tocarla. Las tres de obra llevan un punto en su tecla.

**En el teléfono no hay nada arriba.** La única navegación es el dock de
vidrio flotante donde llega el pulgar: seis iconos sin texto y una píldora que
viaja bajo el activo, como en el resto de la suite.
6. **Contacto** — cuatro accesos en vidrio: WhatsApp, Gmail, Instagram y la
   tarjeta `.vcf`. Sin texto de venta.

### Lenguaje visual

**No hay color de fondo: hay un campo.** Cuatro masas de luz desenfocadas
derivan muy despacio detrás de todo, con grano de película encima y una base
grafito (`#15161b`) que nunca llega a negro. El negro plano de la v8 hacía
que la página se leyera básica, y los azules y violetas saturados de la v9
le daban aire de portada de IA: ahora el campo se mueve en tonos de piedra,
hormigón y luz de tarde. **El mismo campo en todas las capas** — archivo y
fichas incluidos, sin tintes por proyecto.

**Vidrio líquido.** El contenido no se apoya en paneles opacos sino en
superficies translúcidas con filo especular (`inset` claro arriba, oscuro
abajo) y un reflejo que sigue al cursor. La clase `.vidrio` lo concentra todo.

El render sigue siendo lo más brillante de la pantalla: el vidrio solo lo
enmarca. Se conservan las reglas del `STICK_UI_SYSTEM`: mono para todo dato
técnico, un solo CTA por bloque, bordes con opacidad y radios.

### Lo que se genera, y cuándo

Tres cosas del sitio no se escriben a mano: se derivan de lo que ya está en
`index.html`. Si cambia el catálogo o el trayecto, se vuelven a correr.

```powershell
node herramientas/preparar-enlaces.mjs   # catálogo -> p/<slug>/, og.jpg, sitemap.xml, robots.txt
node herramientas/preparar-cv.mjs        # trayecto + catálogo -> hoja de vida en PDF
python herramientas/preparar-og.py       # render + logo -> assets/marca/og.jpg
python herramientas/preparar-tallas.py   # renders -> talla de 900 px + mapa TALLAS
```

**Las tallas** se vuelven a correr cuando entra o sale un render. El script
mide los anchos de verdad y reescribe el mapa `TALLAS` dentro del `index.html`,
que es de donde sale cada `srcset` — escrito a mano se desincroniza.

**Las páginas de compartir** existen porque el sitio es un solo `index.html` y
los proyectos se abren con `#slug`: eso basta para un navegador, pero el
rastreador que hace la vista previa de WhatsApp o LinkedIn no ejecuta
JavaScript ni lee el fragmento, así que todos los proyectos salían con la misma
tarjeta. Ahora `…/p/cantabria-23/` es una URL de verdad, con su título y su
imagen, y al abrirla la persona aterriza en la ficha ya abierta.

**La hoja de vida** no tiene datos propios: lee `HITOS`, `UTILES`, el catálogo y
`CONTACTO` del `index.html`, así que el PDF nunca puede desviarse de lo que
cuenta el sitio. Se imprime con el Chrome instalado (`--print-to-pdf`).

## Decisiones tomadas

- **EL TEMA SE DECIDE ANTES DEL PRIMER PINTADO**, en un script del `head`, y
  no con el resto del JS: al final del archivo la página se vería oscura y se
  aclararía de golpe. Y **el modo claro no es una inversión**: el visor, la
  capa del reel y los velos de las hojas se quedan oscuros en los dos temas,
  porque ahí el fondo está al servicio de una fotografía y no de la interfaz.
  Lo que decide no es el tema sino la regla de la casa: el render es lo más
  brillante de la pantalla.
- **OJO CON LAS DOS COSAS QUE NO PASAN POR LOS TOKENS.** El bloque de
  `@media (max-width:900px)` pinta el vidrio **a mano** para ahorrarse el
  `backdrop-filter`, así que necesita su gemelo en claro o el teléfono se
  queda en oscuro a medias. Y los **iconos de la suite son siluetas blancas**:
  sobre fondo claro desaparecen y hay que invertirlos — igual que los logos
  negros de software hay que **dejar** de invertirlos.
- **SE PUBLICA EN `main` CADA VEZ, sin esperar revisión.** Decidido por el
  Señor Stick el 2026-09-16: «siempre que hagas algo quiero que publiques para
  checar». Hasta entonces el trabajo se dejaba en la rama
  `claude/perfil-profesional-arquitectura-00ml0t` y él la fusionaba en el PC,
  que es lo que hacía que viera los cambios un día tarde. Ahora la rama se
  fusiona y se empuja a `main` en la misma tanda, porque GitHub Pages sirve
  `main` y sin eso no hay nada que revisar. **Sigue valiendo lo de siempre:
  nada se publica sin haberlo medido o mirado renderizado antes** — publicar
  rápido no es publicar a ciegas.

- **Las apps se muestran por su ICONO, nunca por una captura.** La v18 ponía
  pantallazos de 30 KB donde el logo no salía por ningún lado; la v19 los
  cambió por el icono de cada app, y la v19.3 quitó del todo la idea de
  enseñar la interfaz. `capturar-suite.mjs` —el script de puppeteer que tomaba
  esas capturas— ya no existe en el repositorio.
- **LO QUE SE AÑADA VA SOBRE `.vidrio`, no sobre un panel nuevo.** La v20
  se escribió una caja propia para las tarjetas de la suite y por eso se leía
  apagada al lado del resto: el sistema no es una paleta de colores, es un
  componente con filo especular, desenfoque y reflejo al cursor, y está en
  `.vidrio`. Antes de inventar una superficie, mirar si Contacto o la barra
  ya la tienen resuelta.
- **UNA PIEZA QUE MANDA, NO SIETE REPARTIDAS.** Se probaron tres rejillas
  —v20, v21 y v22— y las tres se leyeron vacías por la misma razón: repartir
  siete piezas pequeñas por un lienzo ancho deja más fondo que contenido, y
  ajustar las medidas solo mueve el hueco. La v23 lo invierte. Si algún día
  se vuelve a una rejilla, que sea sabiendo esto.
- **Entran las siete y TODAS MIDEN IGUAL DE ALTO.** *(Vale mientras haya
  rejilla; desde la v23 la tira las trata igual y solo un punto marca las de
  obra.)* Esto ha ido y venido: la v19 solo
  dejaba entrar a las de obra, la v19.3 las puso todas pero en dos pesos, y la
  v20 las iguala. Lo que distingue a ATLAS, AROS y QUANTITY es que van
  **primero y con brillo**, no que sean más grandes — una tarjeta más pequeña
  decía que esas cuatro importaban menos, y no es lo que se quiere decir.
- **Un icono que falta no deja un hueco: deja su inicial.** Los `LOGO.png` de
  origen viven fuera del repositorio, así que el sitio declara la ruta de los
  seis aunque el archivo no esté y un `onerror` pone la letra mientras tanto.
  Cuesta un 404 por icono ausente —desde la v19.4, ninguno— y a cambio el día
  que se corra `preparar-suite.py` aparecen solos sin tocar el `index.html`.
  Con los seis, la suite entera pesa **26 KB**.
- **El texto de Sobre mí dice lo que pasa, no lo que suena bien.** La versión
  anterior afirmaba que «los espesores, los apoyos y **la luz** se replantean
  en obra». La luz no se replantea: era una enumeración bonita y falsa. Una
  frase de portafolio que un ingeniero puede desmontar en dos segundos cuesta
  más de lo que aporta.
- **Un recorrido con marca ajena no entra en el portafolio.** Los seis que
  había llevan quemado en el cuadro el logo de BELVAL o el de VISUAL 3D
  STUDIO —en Ruitoque y en el Lote 23, a pantalla completa— y los de La Punta
  rotulan las habitaciones con **nombres propios de los clientes**. Un
  portafolio que enseña el trabajo de Kevin firmado por otra oficina se
  contradice a sí mismo, y los nombres de terceros no se publican. Se
  descartó recortar el encuadre: haría falta un 15-18 % por lado, y esos
  vídeos ya se ven blandos a 720p. **Los archivos siguen en el repositorio**;
  lo que se quitó es el campo `video` del catálogo, así que devolverlos es
  una línea el día que existan recorridos limpios.
- **El contacto va codificado en el fuente, no en claro.** El repositorio es
  público y los rastreadores buscan justo cadenas con forma de correo o de
  teléfono; en base64 no hay nada que reconocer, y los enlaces se arman en el
  navegador. No es cifrado: detiene al que barre en masa, no al que mira. Por
  lo mismo la tarjeta `.vcf` se genera al vuelo — un vCard útil lleva los
  datos en claro y no debe existir como archivo en el repo.
- **Las cifras se cuentan, no se escriben.** `10 proyectos · 97 imágenes ·
  6 recorridos · 8 ubicaciones` sale del catálogo en cada carga. Una cifra
  escrita a mano se queda vieja el día que entra un proyecto, y en un
  portafolio una cifra vieja es peor que ninguna.
- **La capa de bienvenida NUNCA recibe el puntero.** Cubre la ventana entera
  con `z-index:400`, y si su animación no llega a correr se queda tragándose
  todos los clics del sitio. Pasa de verdad: Chrome congela las animaciones de
  una pestaña en segundo plano, y medido en una pestaña de fondo seguía opaca e
  interceptando el puntero **78 s después de cargar**. Va con
  `pointer-events:none` y además el JS la retira cuando su animación termina —
  o pasado un plazo si no termina, contado desde que la página se ve.
- **Copiar al portapapeles necesita un plazo, no solo un `catch`.** Cuando el
  navegador no reconoce la llamada como gesto del usuario, la promesa de
  `navigator.clipboard.writeText` **no rechaza: se queda pendiente para
  siempre**, y el botón se quedaba sin decir nada. Hay tres caminos: la API
  moderna con `Promise.race`, `execCommand` sobre un textarea, y abrir la
  página para que el enlace quede en la barra de direcciones.
- **La hoja del sistema (`navigator.share`) solo en pantallas táctiles.** Chrome
  de escritorio también la expone, pero ahí abre el diálogo de Windows, que es
  un rodeo para algo que en un computador se resuelve pegando el enlace. Se
  mira `pointer: coarse`, no si la API existe.
- **El CV se mide, no se tantea.** Salía en dos hojas y cada ajuste a ojo fallaba;
  medido en el navegador, el documento pesaba **300,3 mm contra los 297 de un
  A4** — sobraban 3,3. Y el `break-inside:avoid` en la rejilla empeoraba las
  cosas: hacía saltar de hoja un bloque entero teniendo sitio.
- **El reel se monta aparte, no en este repositorio.** Vive como proyecto de
  video propio en `01. PROYECTOS` → `06. VIDEO - REEL STICK INDUSTRIES`,
  con su bitácora; aquí solo entra el MP4 comprimido. El sitio no es el sitio
  donde se edita video.
- **El reel arranca CON sonido, y cae a mudo solo si el navegador lo
  bloquea.** Arrancar muteado era lo correcto cuando el reel no llevaba
  música; ahora sería esconder la mitad de la pieza. Y se puede intentar:
  quien llega a la capa acaba de pulsar el cartel, y ese gesto es justo lo que
  los navegadores exigen para dejar sonar un video solo. Si aun así `play()`
  es rechazado, se reintenta en silencio y un aviso dice dónde está el
  control de volumen. Verificado: con un clic real, `muted` es `false`.
- **El `<video>` del reel se CREA al abrirlo y se DESTRUYE al cerrarlo.**
  Dejarlo en el HTML —aunque sea con `preload="none"`— basta para que algunos
  navegadores pidan los primeros bytes al montar la página, y son 12,6 MB que
  nadie ha pedido. Medido: con el cartel, la página está lista con **0,59 MB y
  ningún MP4 solicitado**.
- **El cartel del reel es un `<button>` con una imagen, no un `<video
  poster=…>`.** Un `<video>`, aunque no reproduzca, reserva decodificador y
  negocia el archivo.
- **Y ANTES QUE EL ORDEN, MANDA LA ESPECIFICIDAD.** Es el otro modo de perder,
  y pasó dos veces en la v31 con el visor: `.visor-nav.prev` lleva dos clases,
  así que un `.visor-nav { top:auto; margin-top:0 }` de una sola clase no lo
  apaga **por mucho que vaya después**. Cuando la regla que se quiere pisar
  usa dos clases, hay que apagar **todas** sus propiedades con dos clases —
  apagar solo una deja la otra puesta y el fallo se ve a medias.
- **EN CSS, A IGUAL ESPECIFICIDAD MANDA EL ORDEN.** Se tropezó cuatro veces en
  la v27 con el mismo error: una regla escrita antes que la que quiere pisar no
  hace nada. Antes de dar por hecho que un `display:none` o un `padding` no se
  aplica, buscar **todas** las reglas de ese selector y mirar cuál va última —
  en este archivo `.seccion-cuerpo` tiene tres.
- **Lo de móvil se comprueba dentro de un `<iframe>` de 390 px.** El Chrome
  headless de esta máquina no baja de 500 px de ancho, así que medir «en móvil»
  a 520 escondió durante días que el menú no cabía. Dentro del marco, las media
  queries responden a su ancho.
- **EL SISTEMA SON SIETE ARCHIVOS, Y HAY QUE ABRIR EL QUE TOCA.**
  `STICK_UI_SYSTEM.md` es solo el índice. La navegación inferior es la **§8 de
  `partes/02-shell.md`**, que trae la tabla de medidas exactas y una **§8.4
  «Equivalente sin React» escrita para apps de un solo HTML como esta**, con su
  CSS y su JS listos para copiar; el CSS canónico de `.glass-dock` está en
  `nucleo/index.css`. Se tardaron tres versiones en el dock por construirlo
  desde la bitácora de BUDGETS, que enuncia la regla pero no da las medidas.
  Las dos son de Drive y se leen desde aquí.
  El sistema dice cómo leerlo: **copiar los bloques tal cual**, y si el código
  real diverge, **manda el sistema** — se reporta la divergencia, no se replica
  ni se «mejora» sin preguntar.
- **LA NAVEGACIÓN INFERIOR JAMÁS LLEVA TEXTO**, y lo que marca la activa es
  **una píldora blanca sólida con el icono en negativo encima**. Solo iconos,
  en cualquier ancho y en cualquier estado. El nombre va en `aria-label` y
  `title`. Y el dock **va ceñido a su contenido**: sin etiquetas mide lo mismo
  en cualquier pantalla, y eso es lo que lo hace idéntico entre las apps —
  estirarlo al ancho de la ventana lo convierte en otro objeto.
- ~~**En pantallas de menos de 400 px el rótulo de la barra se va, el isotipo
  se queda.**~~ Superada en la v28: por debajo de 700 px no hay barra arriba
  de ninguna clase, así que no hay rótulo que esconder.
- **Manda STICK INDUSTRIES, firma Kevin Gil.** La barra y la entrada llevan
  el logo; el nombre propio vive en la portada, en el pie y en Sobre mí.
  Decidido por Kevin el 2026-09-10, cerrando el pendiente que arrastraba
  la v13.
- **VISUAL 3D STUDIO solo en el trayecto.** Cerró el 2026-08-29: presentarlo
  en portada o en contacto sería falso. Como hito de trayectoria es cierto y
  suma, así que ahí se queda, y al lado va el hito de STICK INDUSTRIES.
- **El logo se vectorizó, no se reescribió con una fuente.** Buscar una
  tipografía parecida habría dado un logo *casi* igual, que es peor que uno
  igual: se traza el original con marching squares y queda exacto.
- **Los contadores de la D y la R obligan a un solo `path`.** Un contorno
  encerrado en otro solo se lee como agujero si comparten `path` y hay
  `fill-rule="evenodd"` declarado EN el path, no heredado del `<svg>`.
- **El logo NO se traza sobre la imagen ampliada.** Ampliar con Lanczos antes
  de buscar contornos parecía más preciso y era lo contrario: los trazos
  finísimos de INDUSTRIES se difuminaban y cerraban esos mismos contadores.
- **La entrada anima el SVG, no reproduce un video.** Un sting renderizado
  obligaría a descargar megabytes antes del primer cuadro, en el momento más
  sensible de la carga; el SVG pesa 10 KB, es nítido a cualquier tamaño y
  `prefers-reduced-motion` lo apaga sin más.
- **El favicon es la flecha con la cola CORTADA**, no la flecha entera
  reducida —que a 32 px es un pelo horizontal— ni recortada contra el borde
  del cuadro, que se lee como un accidente de encuadre.
- **Un solo archivo HTML.** El sitio no tiene estado ni datos dinámicos.
- **El catálogo espeja la carpeta** `05. STICK INDUSTRIES\99. MARCA\
  PROYECTOS PORTAFOLIO`: los cuatro de `PRINCIPALES` abren la vitrina y los
  de `SECUNDARIOS` completan el índice.
- **La portada de cada proyecto es su render de FACHADA**, sin excepción
  (en carpintería, el closet o la cocina que hace de tal).
- **`arch` separado de `slug`.** El identificador del proyecto y el prefijo
  de sus archivos son campos distintos: así se pudo renombrar «Casa Will» a
  «Casa Campo» o partir Lebrija en dos proyectos sin mover 200 archivos.
- **Renders no curados como material adicional**, en una tira aparte al pie
  de la ficha, más tenue que la selección.
- **El desplazamiento suave se anima por JS.** `scroll-behavior:smooth` y
  `scrollTo({behavior:'smooth'})` no llegan a ejecutarse en esta página —
  medido: el instantáneo mueve, el suave deja el scroll quieto. Los saltos
  del menú se quedaban sin encuadrar por eso.
- **`justify-content: safe center`** en el cuerpo de cada sección: con
  `center` a secas, un contenido más alto que su hueco se desborda por
  ARRIBA y la barra fija le come el título.
- **La ficha va por encima del índice** (z-index 260 contra 210). Al revés,
  abrir un proyecto desde el índice lo montaba tapado y solo aparecía al
  cerrar el índice: era el fallo de «no abre, pero al cerrar me lleva».
- **Los logos de software van a color siempre.** El gris que se revelaba al
  señalar escondía justo lo que hay que mostrar.
- **Marca de agua propia: se elimina recortando 12% del encuadre**, no con
  `delogo` de ffmpeg, que deja borrón sobre líneas rectas.
- **En la portada las letras no se animan con `transform`**: rompe el recorte
  de `background-clip:text`. Se animan `opacity` y `filter`.
- **El rótulo vertical se desplaza en el contenedor, no en el texto**: dentro
  de `writing-mode` vertical con `rotate(180deg)` los ejes quedan girados.
- **La ficha se funde mientras el clon viaja**, no al aterrizar, y el clon
  **no se quita de golpe: se funde** sobre la imagen real ya colocada debajo.
  El contenido de la ficha arranca su entrada a los 340 ms, con el clon aún
  en vuelo. Los tres juntos son lo que quita el corte al abrir un proyecto.
- **La ficha es opaca.** Translúcida dejaba leer el texto de la página por
  detrás de los renders.
- **La ficha no lleva párrafo descriptivo ni año ni estado**: basta el título
  sobre el render. Debajo queda una sola cinta con DÓNDE y CUÁNTAS.
- **El lugar se responde girando un globo**, no escribiéndolo: canvas 2D con
  proyección ortográfica que rota hacia las coordenadas del proyecto según
  sube la cinta por la pantalla. Sin librerías. Las coordenadas son de
  MUNICIPIO, no del lote.
- **La galería reparte filas completas por JS** (`repartirFilas`): dos piezas
  iguales o una a lo ancho, y lo que sobre ocupa su fila entera. Con la
  retícula CSS de 6 columnas de la v8, un número impar dejaba hueco negro.
  La tira de material adicional usa `flex-grow`, que por definición tampoco
  puede dejar hueco.
- **El material adicional no se anuncia con texto**: un filo que se dibuja al
  entrar en pantalla y la cifra. Las piezas suben en cascada detrás.
- **El visor cambia de imagen con dos capas**, no cambiando el `src`: la que
  sale se va con desenfoque hacia un lado y la que entra llega del contrario.
- **Los logos de software van por ETAPA, no en un muro**: Modelo →
  Representación → Apoyo. Se probaron y descartaron, en este orden, la
  rejilla de placas, la órbita en monedas de vidrio y la constelación
  flotante. Lo único que sobrevivió de todas ellas es el resplandor, que
  sale de `drop-shadow` sobre el PNG y por eso toma la silueta del logo y no
  la de un contenedor.
- **La escena de Proceso YA NO ESTÁ EN EL SITIO** — ni ella, ni sus fotogramas
  en `assets/proceso`, ni `preparar-proceso.ps1`. Las tres notas que siguen se
  conservan porque la lección vale para cualquier reproducción cuadro a cuadro
  que se intente después, no porque describan algo que hoy se pueda abrir.
- **La escena de Proceso era una SECUENCIA DE FOTOGRAMAS en canvas, no un
  `<video>`.** Con vídeo hay que mover `currentTime` en cada cuadro, y un
  salto pedido antes de que resuelva el anterior se descarta: medido en
  Chrome, el vídeo se quedaba clavado con `seeking` en `true` para siempre,
  con `readyState` cayendo de 4 a 1. Dibujar la imagen que toca no depende
  del decodificador. Se regenera con `herramientas/preparar-proceso.ps1`.
- **La secuencia va a 1920 px y calidad 86** — 80 cuadros, 13 MB. Se probó
  a 1040 px para ahorrar peso y el resultado fue un render blando: en un
  portafolio de visualización la imagen ES el producto, así que aquí el peso
  cede. El lienzo además limita su densidad de píxeles al ancho real de la
  fuente, porque pedirle más solo estira la imagen.
- **La secuencia no compite con la portada**: solo el primer cuadro entra
  antes, y el resto espera al evento `load`. Hasta que la página está lista
  se descargan ~2,3 MB y **un** fotograma; los otros 79 llegan después.
- **Los escudos del trayecto van sin burbuja y a 64 px.** El eje se corta con
  una sombra del color del fondo, no con un disco. Del logotipo de la UPB se
  recortó **solo el escudo**: el texto va en negro y desaparecía sobre el
  fondo oscuro.
- **Canva y Excel quedaron fuera** del listado: restan en un portafolio de
  visualización. Los logos negros (Twinmotion, ChatGPT) van invertidos.
- **`overflow:hidden` en la sección Sobre mí**: el orbital es más alto que la
  ventana y sus satélites aparecían flotando sobre Contacto — y provocaban
  desbordamiento horizontal en móvil.
- **Los bloques con `overflow:hidden` que animan texto llevan
  `padding-bottom` compensado con margen negativo**: sin eso el recorte corta
  los trazos que bajan de la línea base (la g de «Ingeniero»).
- **Las capas modales van FUERA de `.lienzo`.** Dentro, su `z-index` se mide
  contra el del lienzo y la barra fija del sitio se dibujaba encima del
  archivo. Ficha, índice y visor son hermanos del lienzo, no hijos.
- **El índice también es opaco**, por la misma razón que la ficha.
- **Las columnas del archivo las fija el JS** (`ajustarRejilla`): elige el
  número que deje la última fila llena, y cuando el filtro deja menos
  proyectos que columnas los acota a 420 px y centra la fila, en vez de
  estirarlos de borde a borde.
- **En móvil las piezas de la galería llevan `flex:none`.** Al apilar, el eje
  principal pasa a ser el vertical y `flex:1 1 0` mandaba sobre `height`: las
  imágenes colapsaban a cero y la galería era un hueco vacío.
- **Con `prefers-reduced-motion` hay que devolver el `filter`, no solo la
  opacidad.** Las letras del titular arrancan en `blur(16px)`; al matar las
  animaciones se quedaban borrosas aunque fueran opacas.

## Medido

**0,59 MB y 8 peticiones hasta que la página está lista** (Chrome real,
2026-09-10, con el reel ya publicado). **Ningún MP4 se solicita**: los 12,6 MB
del reel solo se descargan si alguien pulsa el cartel.

Antes fueron 1,1 MB, y antes de eso 2,26 MB.

~~Después de `load` llegan los 3,8 MB de la secuencia de Proceso~~ — eso dejó
de pasar cuando la escena salió del sitio: hoy no se pide ningún fotograma.

**MEDIDO EN UN TELEFONO, que es lo que faltaba** (v32, 2026-09-16, a 390 px y
servido en local): **0,86 MB hasta `load` con DPR 2** y 2,22 MB con DPR 3,
contra 2,21 y 2,50 antes de la tercera talla. Las cifras de abajo son de
escritorio y no se comparan con estas.

**Medido de nuevo el 2026-09-16**, con la v20 puesta y los seis iconos en su
sitio, servido en local: **33 peticiones y 2,33 MB** con todo cargado
—incluidas las hojas de la vitrina, que entran perezosas y no cuentan para
«la página lista»—, y de ahí la suite entera son **25,8 KB**. **Ninguna
petición falla**: los tres 404 de los iconos ausentes desaparecieron al
correr `preparar-suite.py` en la v19.4.

**Esa cifra NO se compara con los 0,59 MB de arriba**, que se midieron en
Chrome real y hasta el evento `load`. Queda pendiente repetir aquella
medición como se hizo entonces, que es la que dice lo que cuesta abrir el
sitio.

~~Sigue pendiente una tercera talla de ~800 px para las hojas de la
vitrina.~~ **Hecha en la v32**, a 900 px y para las 97 imágenes, no solo para
la vitrina. No tocó la calidad: una pantalla densa sigue recibiendo la de 1600
o la de 2560: lo único que cambió es que ahora existe una opción para quien no
puede mostrarlas.

## Decisiones abiertas

1. **Marcas de BELVAL** incrustadas en los recorridos de LOTE 23 y CAZADORES
   (la oficina donde hace prácticas). No se quitan sin rehacer el render.
2. **Renders sin usar en `assets/renders`**: `snacks-*`, `estudio-solar-*` y
   `cocina-comedor-*` ya no los referencia el catálogo, porque esos tres
   proyectos no están en la carpeta curada. Siguen en disco.
3. Los nombres de menores que había en los rótulos de LA PUNTA quedaron
   resueltos solos: la ficha ya no rotula las imágenes con nombre propio.
4. **`assets/producto/pindi-*.webp`**, 4 archivos y 256 KB, no los enlaza
   nadie: ni el `index.html`, ni un script, ni esta bitácora. Se quedan
   porque borrar material de Kevin no es una decisión de una sesión de
   limpieza — pero si no van a volver, sobran.

## Qué falta aportar para que sea más inmersivo

En orden de impacto:
1. **Fotos de obra construida en el mismo encuadre del render** — es el
   argumento más fuerte de su perfil: no solo visualiza, construye.
2. **Vista 3D.** Acordado para una segunda vuelta, en este orden:
   órbita por secuencia de 36 renders (sin librerías), panorámica 360
   equirectangular, y `<model-viewer>` con un GLB solo para un proyecto
   emblema.
3. Capturas del modelo en Revit (alambres o clay) para mostrar el paso previo.
4. Un retrato suyo.
5. Fechas reales y cliente de cada proyecto.

## Cómo verlo

```powershell
cd "C:\Users\kevin\Documents\KEVIN\05. STICK INDUSTRIES\99. MARCA\02. PORTAFOLIO"
python -m http.server 8899
```

**Ojo con el vídeo.** `python -m http.server` no soporta *Range requests*, y
sin eso NINGÚN `<video>` reproduce en local — ni el reel ni los recorridos de
las fichas. No es un fallo del sitio: en GitHub Pages funcionan. Para probarlos
en local hace falta un servidor que responda 206.

Desde el teléfono, con el PC en la misma red Wi-Fi: `http://192.168.0.103:8899`


## 2026-12-18 — Logo nuevo (marca v1.1)
Pedido del Señor Stick. `preparar-marca.py` reescrito: toma de `99. MARCA` el logo limpio
(`07. FUENTE\logo-limpio.json`, mismo `viewBox 0 0 3572 1412`, así que la animación de la entrada no
cambió), el isotipo (`01. LOGOS\03. FLECHA\02. SVG`, recortado, con `width/height` puestos para que un `<img>` no
lo tome como 0 × 0) y los iconos (`04. ICONOS`). Regenerados `stick-industries.svg`, `isotipo*.svg`,
`favicon.svg`, `favicon-32/180/512.png`, el `#logo-vivo` de `index.html` y `og.jpg`. Verificado: la
entrada dibuja el logo nuevo sin errores de consola; isotipo, favicons y og revisados renderizados.
Las dos piezas del reel (proyecto de video aparte) siguen con el logo viejo.

## 2026-12-17 — Mudanza a stick-industries
El repo pasó a la organización `stick-industries` (orden del Señor Stick: todo lo de GitHub Pages va ahí). Dirección nueva: **https://stick-industries.github.io/PORTAFOLIO/**; la vieja redirige. Todos los enlaces (canónicos, sitemap, robots, fichas `p/*`, `preparar-enlaces.mjs`) apuntan a la org nueva y STICK LIFE a `https://sticklife.vercel.app/`. Publicado y verificado. `AGY.md` revisado: sus dos entradas ya estaban integradas; queda sin versionar (repo público).
