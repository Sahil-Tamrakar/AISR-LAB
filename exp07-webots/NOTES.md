# Experiment 7 Notes – Sahil Tamrakar (500121815)

## Run environment
- Webots R2025a, Windows 11, Python 3.12.1
- Reference run data from `reshamrajs/webots-robotics-sim` (macOS Apple M-series)

## Table 7.1 – E-puck Swarm (5 robots, 120 s, 16×16 grid, 10 cm cells)
| Setting | Mean path/robot (m) | Worst stuck (%) | Coverage (%) |
|---|---|---|---|
| default cruise=0.5 | 6.43 | 2.7 | 75 |
| cruise=0.9 | 9.20 | 75.7 | 89 |
| cruise=0.2 | 2.73 | 0.3 | 55 |
| gain=1 | 6.44 | 5.1 | 77 |
| gain=10 | 6.46 | 1.9 | 82 |
| speed=0.5 | 3.40 | 0.5 | 61 |
| noise=0.3 | 6.44 | 2.1 | 74 |

## Table 7.2 – Pioneer Lidar (1 robot, 180 s, 16×16 grid, 50 cm cells)
| Setting | Distance (m) | Stuck (%) | Coverage (%) |
|---|---|---|---|
| default | 83.6 | 0.0 | 23 |
| bubble=0.15 | 13.4 | 77.4 | 12 |
| bubble=0.9 | 79.8 | 0.0 | 24 |
| k_turn=0.5 | 74.3 | 0.0 | 29 |
| k_turn=6 | 83.5 | 0.0 | 23 |
| lookahead=1.2 | 69.9 | 0.0 | 23 |
| lookahead=5 | 83.6 | 0.0 | 23 |
| max_v=1.2 | 85.6 | 0.0 | 21 |
| stop=0.8 | 10.9 | 85.0 | 11 |

## Exercises attempted
1. Exercise 1 (Speed vs Safety): swept cruise = 0.2, 0.5, 0.9; Figure 7.4 shows coverage rises
   with speed but worst-stuck increases sharply at cruise=0.9 (75.7%).
2. Exercise 6 (Escape the loop): Analysed k_turn=0.5 as a lazy-steering intervention:
   coverage improved from 23% (default) to 29% by taking wider curves that broke the closed loop.
