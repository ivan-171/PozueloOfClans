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
