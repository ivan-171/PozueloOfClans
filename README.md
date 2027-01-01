# Pozuelo of Clans
Juego de estrategia móvil inspirado en el ciclo clásico de construir, entrenar, explorar rivales IA, elegir a quién atacar y obtener botín y copas. Sin multijugador real y sin monetización. La aldea homenajea Pozuelo de la Orden; las otras aldeas son ficticias.

**V1.0**: Ayuntamiento, ermita, bar, casas ficticias, cultivo, pozo, pósito, cuartel y defensas. Mejoras en tiempo real, dos constructores, producción incluso al ausentarse (hasta 8h), tres tropas, búsqueda de rivales, saltar candidato, desplegar desde los bordes, ataques automáticos, tres estrellas, botín, copas e historial. Guardado local. No depende de una conexión para jugar tras cargar.

Fuentes: trazado simplificado de calles de OpenStreetMap, © OpenStreetMap contributors (ODbL), https://www.openstreetmap.org/copyright. Los edificios y sus posiciones de juego son una interpretación, no un plano de viviendas privadas. Referencia ermita de Santa Ana https://www.boe.es/diario_boe/txt.php?id=BOE-A-1998-19568. Arte dibujado mediante Canvas, no imágenes extraídas de otros juegos.

Construcción: `node build.cjs`. Pruebas del motor: `node test.cjs`. Consulta PLAN.md para las diez entregas previstas.

**V2.0**: 12 miniaturas originales modeladas en Blender y renderizadas en perspectiva isométrica (ermita con pórtico, espadaña, bar con toldo y toneles, Ayuntamiento con balcón, etc.), campos alrededor del pueblo, mejor encuadre móvil. Se puede mover cada edificio y renombrar las casas ficticias localmente. Los nombres se guardan en el navegador, no se vinculan con casas reales. Guardados V1 compatibles. 
Pruebas: `node test-v2.cjs` (20.000 intentos de traslado además de alias y casos inválidos); `node test.cjs` (500 incursiones). QA en Chrome 393×852: traslado libre/ocupado, alias persistente, entrenamiento, búsqueda, salto y victoria de tres estrellas. 
Modelos procedurales reproducibles: `blender -b -t 6 --python render_sprites.py`. Las miniaturas WebP se empaquetan en sprites-v2.json para juego sin dependencias externas.

**V3.0**: nuevo motor de combate (las incursiones V1/V2 ya iniciadas mantienen su motor). Mozo cuerpo a cuerpo, arquera a distancia y fortachón que prioriza defensas; rutas alrededor de obstáculos, ataques que aplican daño al contacto y se cancelan si atacante u objetivo cae antes; PS, impacto y KO visibles, tres miniaturas Blender más y los tres tipos caben juntos en el panel móvil. 
Pruebas: `node test-v3.cjs` 1.200 batallas por seis niveles, 261.866 impactos y 414.709 comprobaciones de proyectiles en curso; precisión de daño, objetivo vivo, camino alrededor de tapia, expiración y cobro único. Prueba real de navegador en 393×852: despliegue individual de fortachón, grupo restante, recarga a 10% y victoria 100%, +440 monedas +381 cereal +60 copas, historial persistente. El equilibrio de niveles altos se revisará en próximas versiones.

**V4.0**: producción pasiva exacta por tramos (antes y después de terminar una mejora), incluso al regresar tras ausencia de hasta ocho horas, ocupación de los dos constructores, cuenta atrás y barra de obra, ingresos por minuto y capacidad de almacenes. Tiempos de mejora escalan con el nivel; cada nivel del cuartel por encima de 1 añade dos plazas. Reponer la última formación de ataque en un toque con coste y duración visibles, sin compras parciales si faltan recursos.
Pruebas: `node test-v4.cjs` 2.000 casos aleatorios de producción a saltos vs tiempo continuo, sin pérdida por retroceso del reloj, gasto/cola y límites; regresiones V3. QA 393×852: dos obras simultáneas y tercera rechazada, granja 30→60 cereal/min, progreso tras recarga, victoria 100%, reponer 9 por 400 cereal en 33s, formación 5/3/1 recuperada; una casa termina mientras Ayuntamiento sigue en obras y su etiqueta se actualiza sin cambiar la selección.

**V5.0**: exploración de aldeas rivales ficticias con identidad persistente; según copas, Ayuntamiento y tropas disponibles aparecen niveles accesible, equilibrio y desafío. Se inspecciona el botín y número de defensas, se conserva la oferta al volver a casa y recargar, y sólo se paga al pedir otro rival. Seis ligas con copas requeridas y progreso; una victoria de 3 estrellas registra una nueva conquista una sola vez. Resultado distingue recursos acreditados del excedente que no cabe en almacén.
Pruebas: `node test-v5.cjs` 1.400 batallas en siete perfiles y semillas independientes, rangos, identidades, guardado de conquistas, premios reales. Chrome móvil A y B: conserva oferta, cambia al pagar 15 monedas, victoria de tres estrellas y registro persistente después de recarga; almacén lleno +0 monedas y aviso de excedente, cereal y copas correctos.

**V6.0**: guardia de la aldea. Escudo inicial hasta ganar la primera incursión y luego 30 minutos; las incursiones ficticias contra la aldea del jugador se simulan después de expirar el escudo, con nueva protección de una hora. Una sola incursión pendiente al volver (sin acumular castigos). Las pérdidas nunca superan el 6% de cada recurso, 100 monedas, 80 cereal y 8 copas; no hay daños permanentes en edificios ni consumo de tropas defensivas. El ensayo de defensa es gratuito, no altera ningún recurso o copa. 
Pruebas: `node test-v6.cjs` 1.200 pares de simulaciones antes/después de mejorar defensas, compatibilidad de guardados, protección/ausencia extendida, recarga sin duplicar, ensayo sin mutación. Chrome móvil: escudo vencido sintético, una sola incursión 100% (−60 monedas, −42 cereal, −8 copas), recarga 52 copas, escudo 1h; ensayo interrumpido sin penalización ni falso resultado.

**V7.0**: Fragua de Pozuelo modelada en Blender; edificio único desbloqueado en Ayuntamiento 2. Investigación permanente de cada tropa, una a la vez: PS +12% y daño +14% por nivel (redondeo entero), limitadas por Ayuntamiento y nivel de Fragua. La ficha muestra estadísticas actuales/futuras, coste y duración. Las incursiones llevan instantánea de tecnología al empezar, las mejoras posteriores no cambian una pelea en marcha, los guardados anteriores se mantienen.
Pruebas: `node test-v7.cjs` 800 parejas de simulaciones antes/después de mejora (1.600 batallas) y puertas de nivel, snapshots, recarga. Chrome 393×852: Fragua bloqueada en nivel1; construcción 220 monedas al nivel2, investigación del Mozo por 140 cereal y 45s, recarga mantiene cola, nivel2 PS106/daño16, batalla con unidad nivel2 y victoria100%, 108 copas tras recarga.

### V8 — Un pueblo con vida
Vecinos y carros animados de arte original, mapa navegable con zoom y calles públicas etiquetadas al acercarse. HUD fijo y panel desplazable/expandible; escritorio con panel lateral. Efectos de sonido opcionales (sin música), nombres accesibles en recursos. Motor de V7 conservado. QA 320×568, 393×852, 900×850 en Chrome; incursión completa de prueba y persistencia de conquista, copas y sonido.

### V9 — Hitos y objetivos opcionales
Liga → Ver hitos: objetivos permanentes y una incursión diaria, sin rachas obligatorias. Alcanzar un hito en versiones anteriores cuenta; los premios ganados quedan pendientes y no se desperdician si el almacén está lleno. Mapa por teclado: flechas, Intro, Escape. Validado con partida anterior, cobro, escudo, combate y recarga.

### V10 — Auditoría y copia de partida
Liga → Copia de partida. Genera un código portable para conservar tu progreso o llevarlo a otro navegador. Revisa antes de reemplazar: el juego rechaza códigos inválidos y conserva una copia previa local. No incluye una incursión en curso ni una oferta temporal. La auditoría y los resultados de simulaciones están en AUDIT-V10.md. Se completaron las diez iteraciones contra rivales de IA; no hay multijugador real.

### V11 — Dirección visual y HUD
Acción ofensiva visible sobre el mapa, navegación compacta, cámara inicial más cercana, inspector de edificios y tropas ilustrado con los modelos propios. En escritorio los edificios se muestran en rejilla y en móvil conservan desplazamiento táctil. Referencias y plan de la segunda tanda en PLAN-V11-V20.md. Motor y guardados intactos.

### V12 — Tierra de Campos y menús móviles
Dirección artística de pergamino, hierro azul y terracota, sin repetir cajas oscuras. El mapa tiene campos con surcos y más textura, caminos con sombra y tres nuevas miniaturas originales: palomar de adobe, haces de cereal y crucero de piedra. Referencias de arquitectura pública documentadas; son decoraciones ficticias, no emplazamientos privados. UI móvil probada a 320×568 y 393×852, contraste de botones, históricos y combate validado, motor y guardado intactos.

### V13 — La siguiente acción se entiende sola
Sin tropas: el botón principal abre el cuartel. Con tropas listas: busca rival e indica cuántas quedan en cola. Desde un resultado sin tropas, puedes reponer la formación directamente. No cambia la dificultad, no fuerza tutorial ni gasta automáticamente. UI móvil probada con una partida anterior sin ejército, reclutamiento, incursión, resultado y reload.

### V14 — Exploración táctica
Antes de atacar: fortaleza, dificultad relativa, botín máximo y cuánto cabe en el almacén, recuento visual de torres/trabucos y botón de alcance real. Atacar permanece visible en el panel fijo incluso a 320 px. Puedes descartar o continuar la misma oferta tras volver/recargar. 2.000 casos del informe y una incursión real nivel 2 verificadas; combate intacto.

### V15 — Fluidez y combate legible
HUD fijo de combate, zoom más cercano, arcos y proyectiles diferenciados según tropa, salud legible y daño simultáneo agrupado solo visualmente. El mapa evita recalcular árboles/rótulos/terreno y tamaños de lienzo cada frame. La comparación en Chrome móvil emulado está en PERF-V15.md; ~60 FPS y render CPU p95 de aldea 0,4–0,5 ms frente a 0,8–1 ms. No implica el mismo rendimiento en iPhone físico.

### V16 — Mejoras transparentes y ligas veteranas
El inspector muestra el beneficio real de la próxima mejora (p.ej. producción 30→60 cereal/min). En las ligas altas, las fortalezas de ejércitos veteranos tienen defensas adicionales visibles y botín mayor; se conservan las primeras etapas y las ofertas ya guardadas. 5.120 ejecuciones de combate emparejadas con comprobación independiente y 2.000 pruebas de mejoras: BALANCE-V16.md.

### V17 — Pueblo coherente y mejoras visibles
Se conservaron las calles públicas como base; los caminos secundarios ficticios conectan cada edificio y decoraciones, rematan tramos en destinos/cruces/salidas y la plaza del Ayuntamiento tiene pavimento. Trasladar un edificio recalcula su acceso. Cuatro nuevos modelos originales para los niveles de Ayuntamiento/torrre/casa, andamios y progreso visibles durante obras, partículas de recurso solo mientras hay espacio. 1.000 disposiciones y viaje completo de construir/aportar/atacar verificados.

### V18 — Rivalidades con identidad
Núcleo fortificado, anillo, graneros protegidos y aldeas abiertas. Se ven las calles conectadas a los edificios y dos caminos de entrada también en las aldeas ficticias. La distribución cambia sin inflar atributos ni alterar el inicio; comprobación independiente con diferencias de victoria ≤2,5 puntos porcentuales y tres estrellas ≤3,75 puntos porcentuales. Ver BALANCE-V18.md.

### V19 · Pantalla horizontal y accesibilidad
Se adapta a orientación horizontal con mapa y acciones lado a lado, objetivos táctiles de 44px, foco estable al repintar el panel, navegación con estados accesibles y reducción de movimiento. Se comprobó cambiar orientación y recargar durante una incursión sin perder temporizador, tropas o progreso. No cambia el motor ni las reglas de balance.

### V20 · Regreso a la aldea
Tras cinco minutos de ausencia, si hubo progreso efectivo, aparece un resumen discreto de monedas, cereal, obras, tropas e investigación completadas. No concede nada adicional y puede cerrarse. La recarga no duplica recursos o resultados. Véase AUDIT-V20.md para la segunda tanda y sus límites.

### V21 · Territorio rural continuo
Parcelas de cultivo de tamaños distintos, tonos más contrastados, tierra y vegetación sutiles, márgenes y senderos conectados. Los accesos principales prosiguen fuera del tablero (extensiones rurales ilustrativas, no datos cartográficos adicionales), también en aldeas rivales. Se mantienen reglas, atributos de edificios, coordenadas y guardados. Chrome 393×852: vista de exploración, zoom durante combate, 100% tres estrellas, 108 copas tras recargar; aproximadamente 60fps en la prueba, no garantía para iPhone físico.

### V22 · Barrio y gestión más directa
Cinco renders 3D originales: casa encalada y casa de adobe con sus evoluciones, pósito con acceso ancho y sacos. La vivienda conserva su estilo al moverla y mejorarla, y el inspector y miniatura se actualizan cuando acaba una obra. Acciones juntas en una barra táctil; al escoger un edificio, su inspector vuelve a verse, sin perder selección horizontal. Pruebas a 320×568, 393×852 y 844×390, dos mejoras y recarga conservadas.

### V23 · Interacción con el mundo
La selección reconoce los píxeles visibles del edificio, incluidos tejados, y prioriza el que se dibuja delante. Un toque cercano sigue siendo válido como apoyo. Zoom anclado al cursor/gesto y desplazamiento limitado para no perder la aldea. 380.928 verificaciones de máscaras, 1.728 de anclaje y 16 combinaciones de límites. En Chrome: selección directa de casa, torre y ermita, arrastre sin selección accidental, rueda centrada, traslado válido y rechazo fuera de la aldea, incursión real 100% y 108 copas tras recargar. Pinza probada matemáticamente, no en iPhone físico.

### V24 · HUD de juego
Escudo heráldico original, marca compacta y lectura de recursos. En 320×568, encabezado 54px frente a 69px y los botones Mejorar/Mover visibles completos al entrar (44px). Probado igualmente con Ayuntamiento 6, 2200 copas, 1801/1201 recursos, 393×852 y 844×390 sin desbordamiento; no se modifican reglas ni progreso.

### V25 · Recompensas visibles
Un contador discreto en Liga muestra las recompensas disponibles de los hitos ya existentes, no añade premios ni exige rachas. Se actualiza al recibir y cobrar premios, y desaparece sin pendientes. Accessible label anuncia el número real. 2.000 pruebas de contador sin mutaciones; Chrome 320×568 nuevo 0, Ayto2 2→1→0 tras cobrar, recarga conserva. Una incursión completa volvió a mostrar 2, y un almacén lleno no consumió ninguna recompensa. También se quitan avisos redundantes de nivel máximo/obra.

### V26 · Desplazamiento fluido
Caché del terreno con margen de desplazamiento, reutiliza el mapa al arrastrar y lo redibuja solo al exceder el margen o cambiar zoom/edificios. Los caminos públicos que salían de la zona ilustrada ahora se prolongan visualmente más allá del recorte, sin alterar los datos cartográficos. En prueba Chrome 393×852 de 240 fotogramas, p95 CPU al desplazar de 13,8–14,6 ms a 1,1 ms en candidato final; ≈92% menos, no garantía para teléfono físico. Ver PERF-V26.md. Obra y conquista persistentes.

### V27 · Despliegue legible
Una unidad sin reservas queda desactivada y el selector salta a una disponible. Cuando se despliega todo el grupo, se indica que el combate es automático y se desactiva el botón agotado. Retirarse siempre disponible. 4.992 combinaciones de reservas y prueba real: cinco Mozos por teclado, selección automática de Arquera, resto de grupo, recarga durante batalla, 100% y 108 copas tras recargar. Ningún cambio a atributos ni reglas.

### V28 · Reconocimiento y preparación
Ejército disponible desglosado por tipo y cola de entrenamiento en el reconocimiento. Volver al cuartel conserva el rival, y cambiar de rival y atacar quedan juntos, con botones de 44px en 320×568. 2.000 pruebas de lectura sin mutar el guardado; Chrome verificó 9→11 tropas, mismo rival, otro rival por 15 monedas, incursión retirada al 66% con +46 copas y persistencia sin doble cobro.

### V29 · Informe de incursión
Botín acreditado, cereal y copas en tres columnas, objetivo siguiente destacado (buscar o reponer), y excedentes reales. 2.000 casos aritméticos, Chrome 320×568 victoria al 100% (+48 copas, 487 monedas y 316 cereal; 19 excedentes) y retirada al 0% (−12 copas, +0 recursos). Botones de 44px visibles y transición al cuartel. Sin cambiar las reglas.

### V30 · Dirección artística
Renovación general: 31 miniaturas 3D con materiales y nueva iluminación, cinco elementos del paisaje, sombras de silueta, caminos/parcelas más detallados, cámara más cercana, HUD hierro/latón. Motor y guardados intactos. Ver ART-V30.md: comparativa y QA en 320/393/844, victoria 100%, casa2 y 108 copas tras recargar, 21 suites.

### V31 · Combate animado y mapa coherente
Doce poses 3D de marcha y ataque sincronizadas con el evento real, orientación visual, escombros y polvo en derribo, profundidad correcta entre edificios y unidades. Cámara automática al terminar de desplegar; tocar zoom/arrastrar o pulsar seguimiento devuelve control. Sin seguimiento ni poses animadas si se reduce movimiento. Caminos dibujados por capas de red completas, sin contornos de extremos redondos en cruces. 8.316 objetivos de cámara y 144 casos de poses sin mutación, Chrome 393→320→844 incursión de prueba, 100%/3 estrellas, +48 copas (60→108) y guardado. FPS estable 59–60 tras carga inicial; no equipo físico.

### V32 · Arquitectura y regiones
Seis siluetas de Ayuntamiento (cada nivel), cinco de torre y tres paisajes persistentes por identidad del rival: Campiña, Páramo y Encinar. Siete modelos nuevos/rehechos con cámara ajustada y anclaje geométrico, sin recortes; decoración y color no modifican el combate. 10.000 identidades deterministas y 24 correspondencias nivel/arte; Chrome Leyenda 2.200 copas, torre mejorada a 2, tres paisajes observados, rival Encinar conservado tras recarga 320, incursión de 34 tropas, victoria de una estrella 35% +39 a 2239, torre2 y Ayto6 tras recarga.

### V33 · Terreno pintado y claridad de asedio
Material periódico original WebP (25KB) aplicado en coordenadas del mundo y cacheado, surcos más naturales, posición de árboles intacta. Las barras de PS aparecen al recibir daño en vez de saturar con todas las barras; números reales de impactos se recolocan cuando hay espacio y nunca alteran el daño. 20.000 pruebas de límites de etiquetas. Chrome veterano 34 tropas, lectura más clara y 60 FPS/1.1ms en 320 tras carga; B 9 tropas 100%, +48 copas (60→108) y recarga. Motor sin cambios.

### V34 · Menú ilustrado y accesible
Los 42 iconos de menú encuadran el arte original dentro de su control, usando la misma imagen sin descargar duplicados. Precio y duración separados, coste incluido en la etiqueta accesible; estado En obras real. Tres tropas visibles en móvil 320, controles 94×80 dentro de panel, pestañas con contraste uniforme. Chrome compra de fortachón, mejora torre200/20s, incursión con 9 tropas 100% +48 copas, y recarga torre2/icono correspondiente, una tropa entrenada durante combate y 48 copas conservadas. Sin cambios de economía.

### V35 · Paisaje con intención
Los árboles conservan su ubicación si es segura o se desplazan a una margen cercana cuando invaden camino o edificio. Flores cerca de ermita/taberna, carro en era/pósito y madera cerca de casas/fragua, no objetos dispersos sin explicación. Caché del paisaje por disposición de edificios/bioma; no recalcula al desplazar cámara. 85.949 posiciones comprobadas en 1.400 disposiciones. Chrome casa trasladada y mejorada, mapa coherente, incursión completa 100% +48 a 108 y recarga conservó ubicación/nivel. P95 render observado 1.1ms en 393 durante pan y 0.7ms en 320 durante batalla. 

### V36 · Consejos y metas a largo plazo
Ocho hitos opcionales nuevos de ayuntamiento, conquistas y ligas avanzadas. La sección de objetivos muestra recompensas disponibles, los cuatro siguientes, y permite consultar resto/cobrados; se amplía al abrir en móvil para ver la primera acción. Tras un ataque con pocas tropas, aconseja reponer sin comprar automáticamente. Auditoría 360 sesiones sintéticas, holdout mediana de copas Δ+4/+6/−1 y victorias ≤0,30pp; no cambiaron atributos, costes ni combate. 7.310 comprobaciones cobro/migración, 12.696 recomendaciones y suite completa. Chrome 320 veterano cobra 100/70 y recarga 1/14, nuevo jugador ve 4 próximos, victoria 100% +48 deja 1/9 tropa y muestra Reponer, recarga 48 copas. Ver BALANCE-V36.md.

### V37 · Atlas de conquistas
Liga → Ver mapa de conquistas muestra las aldeas ficticias conquistadas con tres estrellas, paginación adaptada al espacio, fortalezas originales y detalle seleccionable mediante toque o teclado. No introduce campañas ni bloqueos ficticios y no altera los guardados. 9.900 casos de disposición e identidad sin duplicación; Chrome móvil 320×568, 393×852 y 844×390 con 15 conquistas, navegación completa y selección de un marcador con Intro.

### V38 · Repeticiones de las defensas
Las nuevas defensas automáticas guardan una instantánea del nivel y posición de los edificios, semilla y reglas del combate. Liga → Guardia → Ver repetición permite reproducir sin volver a pagar pérdidas, a ×1/×2/×4. Los informes anteriores que no guardaron instantánea no se recrean artificialmente. 600 repeticiones exactas, incluida exportación/importación y defensa después de cambiar la aldea. En Chrome 320 se reprodujo el informe real 41%, 0 estrellas, 7/12 edificios; cierre anticipado distinguió progreso y resultado original. 393 tras recarga mantuvo único informe y 60 copas.

### V39 · Caminos de tierra y campos
Material procedural original de grava y color con uniones suaves, anclado al mundo, cruces sin bordes superpuestos, parcelas con márgenes y relieve más visibles. Se conserva el trazado público y las conexiones de juego; la microcurvatura solo es visual. 27.244 comprobaciones de extremos y radios, sin modificar coordenadas. Comparativa Chrome móvil 393, incursión completa 320→844 contra La Atalaya · Palomar: 100%, 3★, +48 (60→108), recarga 393 mantuvo dos victorias, una conquista y 108 copas; atlas real muestra ese rival. Render p95 observado 0,7 ms en batalla horizontal, 0,6 ms en vertical. Motor idéntico a V38.

### V40 · Cartografía de las conquistas
Atlas original sobre pergamino: relieves, arboledas dibujadas a tinta, cultivos, río, pistas y rosa de los vientos. No representa posiciones geográficas reales, no modifica reglas o progreso. 9.900 pruebas de marcadores y páginas idénticas. Chrome 320 (6+6+3), 393 (12+3) y 844 (9+6), selección con Intro de la aldea correcta, 900 copas y 15 conquistas tras recarga.

### V41 · Una aldea más viva
Nueve residentes recorren la red de caminos y conexiones hacia edificios distintos (huerto, casas, bar, ermita, pozo, cuartel, Ayuntamiento), se detienen brevemente, cambian de dirección y usan cuatro nuevas poses de caminata modeladas/renderizadas en Blender. No atraviesan la zona de seguridad de las construcciones; sus recorridos se recalculan si se mueve o construye un edificio. Movimiento reducido usa postura fija. No afectan producción, economía ni combate. 144.000 comprobaciones de posiciones y rutas, incluyendo 20 aldeas de 46 edificios y nueve trayectos iniciales distintos. Chrome 393 casa trasladada de (8,6) a (7,6), mejora de 100 monedas, recarga 320 en obra, incursión con nueve tropas 320→844 100%/3★ +48; recarga 393 conserva casa2/ubicación, 108 copas y la victoria. P95 render observado 0,6–0,7ms en escenas estables, 58–60 FPS emulado.

### V42 · Interfaz de juego y catálogo móvil
Tipografías offline Campos Ledger y Campos Chronicle, subconjuntos adaptados y renombrados de Lato y Lora bajo SIL OFL (licencias incluidas). Texto español comprobado; navegación y costes coherentes. Construir es ahora catálogo vertical de dos columnas que amplía el panel en móvil; al elegir edificio, muestra su coste y cancelar, devolviendo espacio al mapa. El cuartel mantiene tres tropas visibles también en horizontal; nivel en línea indivisible. Chrome 320 catálogo sin horizontal (9 botones 143×57), selección/cancelación 72×47, era construida por130 en (14,14), producción60/min; 393 prepara incursión y 844 completa victoria100% +48; 320 recarga con 1/14 hito ya cobrado y 108 copas. Cuartel horizontal 3 botones 93×85 sin recorte. Motor idéntico.

### V43 · Arquitectura que evoluciona al progresar
Catorce miniaturas originales de Blender: siete familias (era de cereal, pozo, pósito, bar, cuartel, ermita y fragua) con nuevas formas en niveles 2–3 y 4–6. Los cambios se reflejan en mapa e inspector: almacenes altos, porches, cobertizos, brocales de piedra, estandartes y espacios de trabajo. Mismos costes, estadísticas, posición y guardado. 4.200 selecciones de modelos, 884.736 pruebas de máscara de transparencia, 56 recortes de menú sin desbordamiento. Chrome 393 mejora real era 1→2 por130 en12s, icono farm→farm2 e ingresos30→60; recarga320 conserva nivel. Fixture Ayuntamiento6 siete edificios nivel4, selección forge4, incursión de 9 en 393→320 100%/3★ +48 copas (60→108), recarga 393 conserva todos los modelos y progreso. P95 render observado 0,7–1,8ms durante juego, FPS estables ~58–60 tras carga.

### V44 · Paisajes con identidad
Tres especies originales de Blender: encina ancha, chopo esbelto y arbolado bajo de secano, además de la copa anterior. Campiña mezcla especies, Encinar domina la encina y Páramo la vegetación baja. Selección determinista por posición y bioma (30.000 casos), se conserva exactamente la disposición segura de la vegetación (85.949 pruebas), 59 recortes de menú y las 7 familias de edificios. Comparativa en Chrome de los tres escenarios reales durante exploración, preservación de la misma aldea Encinar al recargar 320, incursión completa 320→844 100%/3★ +48 (60→108), 393 recarga una conquista histórica. P95 render observado en juego estable 0,7–0,9ms, 58–60 FPS emulado; cambios rápidos de rival generan picos transitorios de caché. Sin cambios de motor, trazado o progreso.

### V45 · Primer ciclo jugable sin fricción
La preparación de ataque mantiene el reloj en pausa hasta que se despliega la primera tropa; se puede cancelar antes de desplegar sin perder trofeos, tropas ni cerrar el rival. Tras desplegar, el reloj y retirada con confirmación conservan las reglas. Desplegar grupo es la acción destacada. Cuando hay tropas por reponer tras una incursión, el cuartel enseña la reposición arriba con coste y tiempo, sin compra automática. 1.000 escenarios de cancelación/despliegue válidos. Chrome 320 novato: 12s de espera conserva 2:00, cancela al mismo rival/0 copas, recarga 393 en idéntica preparación; una tropa inicia reloj 1:57, grupo restante 320, victoria100% +48 copas. Reponer visible 294×44 a y470–514 (568 de alto); 9 tropas/400 cereal/33s, recarga 844 1 victoria/0 derrotas y 48 copas/1 conquista. Ensayo/repetición siguen contando tiempo (2:00→1:57), y retirada tras desplegar una tropa mantiene -12 copas (60→48), sin cambios al motor.

### V46.0 — modo observación
Una vez desplegada la última tropa, el panel muestra retratos y efectivos vivos por clase, deja la retirada accesible y cede espacio al campo de batalla en móvil. No cambia la simulación, costes ni recompensas. Verificación: 2.000 estados puros y una incursión en Chrome 320×568 → 393×852 → 844×390, victoria y recarga conservadas.

### V47.0 — guardado protegido entre pestañas
Una única instancia actual mantiene el control del guardado. Otra ventana se pausa y pide recargar en vez de escribir datos antiguos; como medida adicional, detectamos cambios externos en el guardado. El combate se pausa en segundo plano y los recursos/obras avanzan al regresar. Las pestañas antiguas no entienden esta protección: ciérralas antes de continuar. Probado con 1.000 trazas de arbitraje, dos instancias del navegador, victoria y restauración con copia previa.

### V48.0 — ruinas de miniaturas 3D
Seis modelos originales de Blender reemplazan los bloques de destrucción: adobe/teja, fortificaciones de piedra, muralla, pozo, era y trabuco. Se muestran en combate, informe final y repetición defensiva; los puntos de vida, colisiones y reglas permanecen intactos. Verificado en tres tamaños de Chrome con una conquista completa y una defensa reproducida al mismo 33%.

### V49.0 — golpes y desenlaces
Diferentes partículas para espada, flecha, cañón y fortachón, fragmentos cuando cae un edificio. Se conserva la lectura de daño real y el ajuste de movimiento reducido. Al acabar, los efectos y números temporales desaparecen para que el informe muestre el terreno sin texto congelado. En Chrome: dos victorias completas y una defensa reproducida, sin duplicar la pérdida de copas.

### V50.0 — cámara que sigue la acción
La cámara automática incluye tanto las tropas vivas como los objetivos cercanos que atacan. Si el ejército se agrupa, puede acercarse más (hasta 2,6×) sin ocultar deliberadamente el objetivo; puedes salir del seguimiento tocando el zoom y volver con el botón de seguir. Las reglas no cambian. Pruebas geométricas y recorrido móvil/vertical/horizontal, victoria, retirada y recarga.

### V51.0 — vista amplia opcional
Después de desplegar todas las tropas, el botón de ampliar campo permite ver más terreno manteniendo los efectivos, el reloj, las estrellas y Retirarse. En las pruebas de móvil de 320×568 aumentó de 348 a 370 px de campo vertical; en 844×390 de 524 a 614 px de ancho. La atribución del mapa permanece visible y al finalizar vuelve el informe habitual.

### V52.0 — profundidad del paisaje
Las copas de árboles se dibujan delante o detrás de edificios, vecinos y tropas según su posición, con las sombras separadas del suelo. Al cubrir una tropa u objetivo activo se vuelven gradualmente transparentes. El motor y las colisiones no cambian; se comprobaron 5.000 casos geométricos, dos conquistas y una defensa completa, más los guardados.

### V53.0 — vida rural
Oveja, cabra y gallinas originales modeladas en Blender merodean por zonas libres de la propia aldea, junto a granjas y casas, lejos de caminos y edificios. Respetan movimiento reducido y desaparecen al explorar o luchar en aldeas ajenas. No alteran recursos ni reglas. Se verificaron 41 suites, 256.000 posiciones de paseo y una conquista completa con mejora de granja.

### V54.0 — conquistas que dejan huella
La plaza de Pozuelo cambia al conquistar 1, 5 y 15 aldeas: pendón, monumento de piedra y copa sobre pedestal. Los tres modelos originales se colocan sólo en zonas libres, sin bloquear caminos, ganado ni edificios. Los hitos tienen un aviso breve al ganar, no modifican las reglas ni requieren gastar recursos. Confirmados en prueba de victoria real, traslado de ayuntamiento y recarga.

### V55.0 — obras reconocibles en el mapa
Los edificios en construcción muestran andamios de madera originales, salientes, travesaños y escaleras adaptados a su altura; la era de cereal usa un carro agrícola. Se conserva la barra de progreso y los timers. Probadas cuatro obras, dos simultáneas, una incursión mientras terminaban y recarga con niveles intactos.

### V56.0 — selección visible
Al pulsar la tarjeta de un edificio, el mapa lo encuadra si queda fuera del área cómoda, sin cambiar el zoom ni mover la cámara cuando ya es visible. Los avisos temporales de la acción anterior desaparecen al seleccionar otra estructura. Probados 13.105 estados geométricos, 44 suites, traslado y mejora de era, victoria y recarga.

### V57.0 — volver y seguir jugando
El resumen al volver muestra ingresos y la obra que terminó, con acceso directo al edificio. Si terminó sólo entrenamiento o investigación, abre el cuartel o la fragua; si sólo hay recursos, permite cerrar sin acciones innecesarias. El ingreso pasivo no se modifica ni se cobra dos veces. Se verificaron 2.000 retornos y las cuatro ramas en Chrome móvil.

**V58.0**: exploración móvil: título resumido sin repetir nombre del rival, tipo de reto visible y alcance de defensa antes del ejército. En 320×568, botón de alcance visible por completo (98×44 px); se puede consultar, cambiar rival por 15 monedas y regresar al cuartel conservando el mismo rival. Sin cambios en motor o balance. 46 suites y 2.000 comprobaciones específicas aprobadas; combate completo en Chrome a 393→844, 100%, tres estrellas, recompensa +48 copas, recarga y reposición comprobadas.

**V59.0**: seis materiales distintos para los cultivos exteriores: cereal, tierra trabajada, verde de cultivo, barbecho y rastrojos con surcos y márgenes naturales diferenciados. Sólo afecta al dibujo del paisaje, no cambia el tablero ni las rutas. 773 parcelas externas, 5.785 surcos y 18.612 marcas verificables. Comparación visual 320/393, combate 844 (100% y +48 copas), recarga 393 y 47 suites aprobadas; p95 de render estable 0,5–1,1 ms en muestras de Chrome emulado.

**V60.0**: renueva Mozo, Arquera y Fortachón: materiales de tela/cuero, rostros suavizados, prendas diferenciadas, quince renders originales de Blender (reposo, pasos, ataques), WebP con transparencia. Las barras de vida se anclan por silueta y postura para no cubrir la cabeza. No cambia combate, reglas ni guardado. 405 verificaciones geométricas y 48 suites; Chrome 320/393/844, combate completo, 100% y +48 copas, recarga y consola sin errores propios.

**V61.0**: las etiquetas de daño buscan más posiciones, evitan barras de vida, mantienen tamaño legible y muestran guía discreta si quedan desplazadas. No se dibujan números de golpes fuera del encuadre. En 17.976 colocaciones sintéticas, área de solape de etiquetas −89,0% y contra barras −96,3%; desplazamiento medio 18,9→31 px (no garantiza cero solapes). Motor intacto. 49 suites y Chrome 320/393/844, dos incursiones completas (9/34 tropas, 100%, +48/+96 copas), recargas exactas, sin errores propios.

**V62.0**: nuevo botón opcional de vista amplia en la aldea vertical. Mantiene economía, navegación, ataque, zoom y atribución OSM; el inspector vuelve al tocar una construcción, elegir una sección o cerrar. No se ofrece durante movimiento/construcción ni cuando hay un resumen de regreso. En Chrome 320×568, mapa 296→436 px (+47%); 393×852, 515→718 (+39%). 768 combinaciones y 50 suites, interacción y teclado, orientación, regreso, batalla 100% y recarga.

**V63.0**: las tres familias de viviendas evolucionan al nivel 4: balconada, casa encalada con porche y contraventanas, casa de adobe con leñera y segundo piso. Tres modelos Blender originales con máscara de selección y recortes ajustados; no cambian las parcelas o costes. 6.000 selectores, 51 suites; mejora 3→4 de 70 s completada mientras se atacaba, traslado, recarga y copas preservadas. Desde esta versión la vista de pruebas se reutiliza sin borrar las anteriores.

**V64.0**: las ocho familias de aldeas rivales ficticias tienen escudos originales (trigo, cuervo, torre, amanecer, castillo, olmo, loma y roca). Identidad consistente en exploración, fachada, batalla, resultado y atlas. No se toca el motor ni la persistencia; nombres antiguos desconocidos conservan el marcador estándar. 8.000 rivales comprobados y 52 suites; atlas con 15 aldeas en 320/393/844, marcadores contenidos, dos conquistas y recargas verificadas.

**V65.0**: el borde amarillo y la cuadrícula son ayudas de despliegue, no decoración permanente. Continúan visibles mientras hay reservas; desaparecen al desplegar la última tropa y no reaparecen al girar o recargar. El área legal, la IA y el combate no cambian. 6.144 estados y 53 suites aprobadas; Chrome 320→393→844, despliegue parcial por teclado, recarga, victoria 100%, +48 copas y persistencia.

**V66.0**: las estrellas ganadas se revelan con una animación breve y discreta de una sola vez; una victoria destaca con acabado dorado y la derrota no reproduce celebración. Las recompensas y las acciones están disponibles inmediatamente, con modo de movimiento reducido previsto por CSS. 16 combinaciones, 54 suites, victoria real 320 (3 estrellas, +48), recarga393 y retirada una tropa al 0% (−12, sin animación) con historial y copas preservados. No cambia ninguna regla.

**V67.0**: la población visual crece con las viviendas y con el ayuntamiento: de 9 habitantes de objetivo inicial a hasta 17, incluyendo un segundo carro, con rutas distintas cuando el trazado lo permite. No añade ocupación a las parcelas ni altera economía o batallas. En 120 planos y 161.500 posiciones muestreadas no hubo colisiones con edificios; 55 suites aprobadas. Chrome 320/393/844, mejora de vivienda, incursión completa 100% (+48 copas), recarga y construcción persistentes; no prueba de iPhone físico.

**V68.0**: pradera continua con borde irregular en lugar de un tablero cuadrado inmediatamente rodeado por cultivos; patios de piedra para edificios cívicos/defensas y tierra apisonada para casas y talleres, con tamaños que respetan la separación. La variante A se descartó por parecer una cinta verde artificial. Se conserva la cuadrícula de ayuda al construir y desplegar, sin alterar motor ni rutas. 204 aristas, 17.933 patios y 306.522 pares comprobados sin solape; 56 suites. Chrome 320/393/844, aldea grande, modo construcción, incursión completa 100% (+48), reposición y recarga.

**V69.0**: las eras de cereal tienen tres miniaturas Blender originales, con caballones de tierra, espigas individuales, mayor densidad y fardos al mejorar, y cobertizo en nivel 4. Sustituyen los postes esquemáticos; los recortes y máscaras se han recalculado. Se conservan posición, escala, economía y reglas. 6.000 selectores y 57 suites, Chrome 320/393/844, mejora real de era1→2, incursión al 100%, recarga y +60 cereal/min verificados.

**V70.0**: durante la exploración, si quedan tropas entrenándose, el botón de ataque indica cuántas están listas y el ejército muestra el progreso de la cola en tiempo real; esperar o atacar parcialmente siguen siendo opciones. Las mejoras que el motor no permite se presentan deshabilitadas con la razón exacta y se activan al cumplirse los requisitos. 1.326 estados de preparación, 1.500 mejoras (673 bloqueos, coinciden con motor), 58 suites. Chrome 320/393/844, espera de 1→9 tropas, cancelación parcial sin coste, incursion completa, bloqueos de nivel/constructor/monedas y recarga.

**V71.0**: las vías cambian de suelo según la región (Campiña arenosa, Encinar más gris, Páramo ocre). En las principales se distinguen marcas suaves de carros al acercar; las menores conservan un acabado de sendero. No modifica coordenadas, rutas o motor. La exploración distingue el rival adaptado de las tropas actualmente listas. 29.980 geometrías, 27.244 anclajes de esquinas, tres paletas y 59 suites. Chrome 393 tres regiones, 320 recarga de rival, incursión 844 al 100%, +48 copas y persistencia.
