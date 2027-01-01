# V36 · Auditoría del bucle de progreso
## Pregunta
¿La progresión propone metas útiles tras Liga Oro? ¿Las recompensas adicionales alteran demasiado la economía inicial? 
## Método
90 sesiones sintéticas de una hora, 30 por estrategia (incursiones, equilibrado, constructor), con motor real, ataques en grupo, entrenamiento, obras, producción pasiva y defensas simuladas. Se comparó baseline V35 (mismo motor V33) con 8 hitos tardíos y recompensas moderadas. Holdout independiente de 90 sesiones por variante, semilla desplazada 99179. No son jugadores reales ni una estrategia óptima. Las sesiones no realizan todas las investigaciones: el conteo de recompensas incluye diaria. Se evaluaron copas, tiempo hasta hall6, victoria, progreso y ausencia de saldo negativo/cap excedido. Se guardan los cuatro JSON y el script.
## Resultados
Baseline: Liga Oro mediana ~15–17min, hall6 ~30min, Roble ~34min. El juego anterior solo tenía 6 hitos y ninguno por liga superior a Oro. Las nuevas recompensas dan aproximadamente 4 cobros tardíos mediana por sesión; no se abonan automáticamente. 
Selección: hall6 mediana varía ≤0,15 min, tasa de victorias cambia <0,6 puntos, copas medianas cambian +23/−9/−30.
Holdout: medianas de copas 1489→1493, 1430→1436, 1434→1433; hall6 29,57→29,39; 30,46→30,56; 30,57→30,28 min. Tasa de victorias cambia +0,17/−0,30/−0,11 puntos porcentuales. No demuestra equivalencia estadística, pero no se observa desajuste grande bajo estas políticas y seeds. No modificamos estadísticas de batalla, scouting, costes, tiempos ni niveles.
7310 casos de migración/cobro único y 6348 acciones recomendadas. Guardados históricos conservan hitos cobrados; los nuevos se habilitan por estado real, sin cobro retroactivo automático. El menú muestra reclamables primero, próximos 4 y resto/cobrados expandibles. 
Actualización B: Hitos autoexpande el panel vertical móvil para que la primera recompensa sea visible sin scroll, cabecera compacta, singular correcto. 12.696 recomendaciones de siguiente acción incluyen cola pendiente además de refuerzo; no se fuerza la compra.
