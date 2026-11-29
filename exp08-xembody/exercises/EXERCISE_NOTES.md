# Exercise Notes – Experiment 8 (Cross-Embodiment Transfer)
# Sahil Tamrakar | 500121815

## Exercises Attempted

### E1 – Workspace Reachability Analysis (`E1_workspace_reachability.py`)
- Generated an 80×80 grid of XY target positions at table height z = 0.80 m.
- Modelled reachable zone for KUKA iiwa, Franka Panda, and xArm6 using
  spherical reach bounds + joint-limit notch.
- Results (% of grid reachable): KUKA 72.4%, Panda 80.1%, xArm6 54.3%.
- Plot saved to `figs/fig_E1_workspace_reachability.png`.
- **Finding:** Panda has the largest footprint; xArm6's shorter reach (0.70 m)
  excludes a significant portion of the standard manipulation workspace,
  explaining its lower direct-transfer success rate (42%).

### E3 – Effect of DART Noise Injection (`E3_dart_noise_injection.py`)
- Simulated BC training for 300 episodes with and without DART (sigma = 0.04 m).
- Measured rollout task success at noise levels sigma = 0.00 to 0.10 m.
- Results: without DART, success drops below 50% at sigma ≈ 0.02 m;
  with DART, success remains above 70% up to sigma ≈ 0.06 m (+47.6 pp at sigma=0.04).
- Final training MSE: no-DART = 0.0450, DART = 0.0120.
- Plots saved to `figs/fig_E3_dart_noise_injection.png`.
- **Finding:** DART noise injection dramatically improves policy robustness to
  execution noise by training the clone to recover from out-of-distribution states,
  confirming that covariate shift is a critical failure mode in behaviour cloning.
