# Camera benchmark V25 vs V26A
Chrome cloud, iframe 393×852, same synthetic initial state, same 240 frame pan path x=100 sin(nπ/60), y=50 sin(nπ/40), zoom reset, alternating order V25→V26→V26→V25. Test instrumentation only in bench pages, not prod. CPU measured from render start through drawing, not GPU/network; frame p95 sample 239 intervals.
| Run | CPU median ms | CPU p95 ms | Frame p95 ms | FPS |
|---|---:|---:|---:|---:|
| V25 A | 9.60 | 14.60 | 18.60 | 55.4 |
| V26 A | 0.30 | 0.70 | 17.50 | 58.9 |
| V26 A repeat | 0.30 | 0.80 | 17.60 | 59.5 |
| V25 repeat | 9.30 | 13.80 | 17.50 | 60.0 |
Approx 94–95% reduction in p95 CPU for this path; FPS similar in the second pair. Not benchmarked on physical iPhone, not guarantee all motions. The cache uses bounded overscan and recrops, and invalidates on zoom/layout/build changes. B adds only illustrative continuation of exterior public endpoints, retaining actual traced geometry; confirm B performance and visual large pans before release. 94,832 crop bounds and 23 trace preservation checks PASS.
B final: same path after correcting rendered exterior ends, 240 frames CPU median 0.50ms, p95 1.10ms, frame p95 17.60ms, 60.0fps. Relative to prior baseline p95 13.8–14.6ms = 92–92.5% CPU decrease. Different repeats, no claim of general FPS multiplier.
Visual B: same 393 fixture pan +255,+90 shows the formerly truncated rural route continuing beyond viewport, no seams; center/zoom, select house, move x8→7,y6, start 100-gold 10s improvement, nine-unit attack 100% and +48 cups; reloaded 108, 2V/0D, conquest and house Nv2 retained.
