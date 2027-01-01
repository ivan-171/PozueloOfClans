# Rendimiento tras la dirección artística V30–35
Chrome emulado, 393×852, recorrido de 240 frames con pan sinusoidal x100/y50 y caché del terreno. Orden alternado V26→V35→V35→V26; mismos ajustes de dispositivo y aldea nueva, cada versión con zoom por defecto (V35 más cercano). No es teléfono físico ni una prueba de batería.
| Versión | CPU mediana ms | CPU p95 ms | Frame p95 ms | FPS |
|---|---:|---:|---:|---:|
| V26, 1 | 0.30 | 0.50 | 17.40 | 60.0 |
| V35, 1 | 0.50 | 0.90 | 17.50 | 60.0 |
| V35, 2 | 0.50 | 0.60 | 17.40 | 59.8 |
| V26, 2 | 0.20 | 0.40 | 17.50 | 59.8 |
V35 usa más tiempo CPU de dibujo por los modelos, sombras, terreno y entorno. En esta prueba el p95 queda por debajo de 1 ms y no se aprecia caída de FPS o frame p95. No extrapolar a iPhone físico. El arranque frío tuvo transitorios de 40–49 FPS en muestras cortas de 35–41 frames durante carga/zoom; cálido regresa a ~60. El nuevo cache de paisaje evita recalcular decoración por cámara.
