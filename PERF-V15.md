# Rendimiento V15 (Chrome, 393×852 emulado)
Dos ventanas de 180 frames por versión, alternando V14 base y V15. Mismo ordenador y vista de aldea; no es una prueba física de iPhone. Medición visible con ?perf=1, no activa por defecto.
| Escenario | FPS | p95 intervalo | p95 tiempo render CPU |
|---|---:|---:|---:|
| V14 aldea A | 59.0 | 17.7 ms | 1.0 ms |
| V15 aldea A | 60.0 | 17.5 ms | 0.5 ms |
| V14 aldea B | 60.1 | 17.4 ms | 0.8 ms |
| V15 aldea B | 60.0 | 17.5 ms | 0.4 ms |
| V15 combate durante impactos | 60.0 | 17.7 ms | 0.5 ms |
| V15 combate final | 60.0 | 17.5 ms | 0.6 ms |
No implica duplicar FPS. El p95 de CPU de render en aldea se redujo a la mitad en esta muestra. El intervalo depende de navegador, hardware y carga. Cambios: caché de terreno/árboles/rótulos, ResizeObserver, escrituras DOM solo con cambios, HUD fijo. VFX categorizados y agrupación de daño del mismo objetivo/instante (solo visual, ningún cambio del motor).
QA 320×568: HUD combate fijo 44px, scrollWidth320; panel expandido canvas CSS 320×187.5 y backing 320×188, ensayo interrumpido sin pérdidas. 393×852 victoria100% (+48 copas), recarga y conquista conservadas. Sin iPhone físico.
