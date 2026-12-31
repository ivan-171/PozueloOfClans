# Auditoría V10 — Pozuelo of Clans
31/12/2026. Juego local contra IA; ninguna cuenta rival corresponde a una persona. Arte 3D original y trazado público de calles OSM, casas interactivas ficticias. Sin pagos ni campaña obligatoria.
## Ciclo probado
Entrar a aldea, producción/obras, entrenar, seleccionar/omitir rival, desplegar, recibir daño al impacto, resultado, botín, copas y conquista, investigar, escudo e hitos, guardar y volver. Regresiones ejecutadas en Node en cada entrega.
## Balance descriptivo
Parámetros iniciales (5 mozos, 3 arqueras, 1 fortachón), despliegue en un borde y 200 semillas por nivel. Victoria = ≥1 estrella. No estima el porcentaje de victoria de una persona.
| Fortaleza | victoria | 3 estrellas | estrellas medias |
|---|---:|---:|---:|
| 1 | 100% | 100% | 3.00 |
| 2 | 97% | 55.5% | 2.39 |
| 3 | 65.5% | 3.5% | 1.10 |
| 4 | 31.5% | 0% | 0.42 |
| 5 | 20% | 0% | 0.22 |
| 6 | 14.5% | 0% | 0.145 |
Hall/capacidad/Fragua permiten progresar antes de enfrentar fortalezas superiores. Se conserva el selector adaptativo (IA). No se endurece artificialmente el arranque.
## Datos y persistencia
- 1.200 incursiones (seis niveles), 2.000 pares de producción por tramos y recargas intermedias, premios sin doble puntuación.
- 500 partidas terminadas con ida/vuelta de copia portable, 488 victorias en la selección adaptativa utilizada. No comparar esta selección con la tabla de fortaleza fija.
- Partidas sintéticas generadas con los motores V1–V8: copia y restauración conservan los estados. V7 y V8 comparten motor.
- Diez mutaciones inválidas de copia más JSON malformado, formato equivocado y exceso de tamaño: rechazadas.
- V9: 1.000 escenarios, expiración diaria, almacén lleno, cobro único, reloj atrás, persistencia. Pruebas heredadas incluidas.
- Una copia de aldea se exporta desde Liga, no durante combate ni en scouting. Nada sale del navegador por cuenta del juego. Copia anterior local reemplazable tras revisión explícita.
## Limitaciones
Chrome y dimensiones emuladas, no iPhone físico; sin usuarios online reales, ranking local contra IA. No certifica ausencia de bugs ni reproduce exactamente Clash of Clans; es una implementación original inspirada en su ciclo.
## QA de candidato real en Chrome
393×852: aldea V1 sintética, 60 copas/1 victoria/Ayto 2; copia válida, copia ajena rechazada, reinicio de fixture a 0 copas/Ayto1, revisión explícita y restauración: vuelve a 60 copas/Ayto2, escudo 39m44s tras recarga. Recuperar anterior ofrece 0 copas/Ayto1 y cancelar conserva 60. Búsqueda, omitir rival 15 monedas, despliegue y recarga en combate, Victoria 91% dos estrellas, +46 copas; vuelta a aldea y recarga 106 copas, 2 victorias y nuevo registro único. Reponer 9 tropas por 400 cereal en 33s, cola guardada, copia con historial y 9 tropas pendientes válida. Fondo/mapa y controles inspeccionados; sin errores de aplicación observados (el navegador registró errores ajenos de extensión). V8 validó 320×568 y 900×850 además de 393×852, el mismo shell permanece en V10.
