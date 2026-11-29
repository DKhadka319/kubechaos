# KubeChaos dataset analysis

## Files

| file | rows | columns |
|---|---|---|
| requests.csv | 1545000 | 12 |
| load_tests.csv | 160 | 18 |
| crash_probes.csv | 7419 | 9 |
| crash_events.csv | 50 | 9 |
| lifecycle.csv | 85 | 5 |
| resources.csv | 328 | 8 |

Total rows 1,553,042.

## Latency of every request (total_ms)

| tool | test | c | requests | mean_ms | sd_ms | p50 | p95 | p99 | max | connect_mean |
|---|---|---|---|---|---|---|---|---|---|---|
| K3s | heavy | 200 | 200000 | 39.77 | 6.87 | 38.0 | 52.0 | 67.0 | 117 | 19.51 |
| K3s | normal | 10 | 45000 | 2.16 | 0.58 | 2.0 | 3.0 | 5.0 | 12 | 1.03 |
| K3s | sweep | 1 | 15000 | 0.06 | 0.24 | 0.0 | 1.0 | 1.0 | 1 | 0.0 |
| K3s | sweep | 50 | 15000 | 10.52 | 3.16 | 10.0 | 17.0 | 25.0 | 36 | 4.86 |
| K3s | sweep | 100 | 15000 | 19.36 | 3.94 | 18.0 | 31.0 | 36.0 | 41 | 9.18 |
| K3s | sweep | 400 | 15000 | 82.58 | 19.71 | 75.0 | 133.0 | 141.0 | 146 | 40.69 |
| Kubernetes | heavy | 200 | 200000 | 32.17 | 5.86 | 31.0 | 42.0 | 55.0 | 94 | 15.71 |
| Kubernetes | normal | 10 | 50000 | 1.72 | 0.49 | 2.0 | 2.0 | 3.0 | 5 | 0.91 |
| Kubernetes | sweep | 1 | 15000 | 0.01 | 0.11 | 0.0 | 0.0 | 1.0 | 4 | 0.0 |
| Kubernetes | sweep | 50 | 15000 | 7.18 | 0.77 | 7.0 | 9.0 | 9.0 | 11 | 3.24 |
| Kubernetes | sweep | 100 | 15000 | 14.24 | 1.65 | 14.0 | 17.0 | 19.0 | 22 | 6.68 |
| Kubernetes | sweep | 400 | 15000 | 56.87 | 7.37 | 56.0 | 72.0 | 82.0 | 85 | 28.3 |
| MicroK8s | heavy | 200 | 200000 | 22.32 | 3.34 | 21.0 | 29.0 | 33.0 | 42 | 10.76 |
| MicroK8s | normal | 10 | 50000 | 1.12 | 0.34 | 1.0 | 2.0 | 2.0 | 6 | 0.58 |
| MicroK8s | sweep | 1 | 15000 | 0.01 | 0.08 | 0.0 | 0.0 | 0.0 | 3 | 0.0 |
| MicroK8s | sweep | 50 | 15000 | 5.83 | 0.77 | 6.0 | 7.0 | 8.0 | 10 | 2.59 |
| MicroK8s | sweep | 100 | 15000 | 13.17 | 2.41 | 13.0 | 18.0 | 22.0 | 26 | 6.15 |
| MicroK8s | sweep | 400 | 15000 | 53.41 | 13.39 | 50.0 | 83.0 | 99.0 | 112 | 26.3 |
| Nomad | heavy | 200 | 200000 | 42.93 | 7.52 | 42.0 | 56.0 | 68.0 | 111 | 16.54 |
| Nomad | normal | 10 | 50000 | 2.42 | 1.08 | 2.0 | 4.0 | 6.0 | 39 | 0.64 |
| Nomad | sweep | 1 | 15000 | 1.01 | 0.18 | 1.0 | 1.0 | 1.0 | 13 | 0.0 |
| Nomad | sweep | 50 | 15000 | 12.29 | 2.49 | 12.0 | 17.0 | 19.0 | 30 | 4.02 |
| Nomad | sweep | 100 | 15000 | 23.96 | 3.66 | 23.0 | 31.0 | 36.0 | 42 | 8.81 |
| Nomad | sweep | 400 | 15000 | 81.43 | 10.62 | 81.0 | 98.0 | 107.0 | 146 | 34.58 |
| Docker Swarm | heavy | 200 | 200000 | 44.56 | 5.89 | 43.0 | 55.0 | 64.0 | 111 | 21.55 |
| Docker Swarm | normal | 10 | 50000 | 2.24 | 0.54 | 2.0 | 3.0 | 4.0 | 15 | 1.02 |
| Docker Swarm | sweep | 1 | 15000 | 0.13 | 0.35 | 0.0 | 1.0 | 1.0 | 9 | 0.0 |
| Docker Swarm | sweep | 50 | 15000 | 11.56 | 1.61 | 11.0 | 14.0 | 17.0 | 24 | 5.16 |
| Docker Swarm | sweep | 100 | 15000 | 24.24 | 5.23 | 23.0 | 32.0 | 49.0 | 67 | 11.41 |
| Docker Swarm | sweep | 400 | 15000 | 92.49 | 16.46 | 90.0 | 126.0 | 147.0 | 181 | 45.02 |

## Speed per run (requests per second, mean with 95% confidence interval)

| tool | test | c | runs | rps_mean | rps_ci95 | rps_cv_pct | p95_mean | failed | stopped_early |
|---|---|---|---|---|---|---|---|---|---|
| K3s | heavy | 200 | 10 | 5010.69 | 183.67 | 5.1 | 52.4 | 0 | 0 |
| K3s | normal | 10 | 10 | 4604.24 | 238.4 | 6.7 | 3.3 | 5000 | 1 |
| K3s | sweep | 1 | 3 | 2262.21 | 121.7 | 2.2 | 0.7 | 0 | 0 |
| K3s | sweep | 50 | 3 | 4739.92 | 1168.43 | 9.9 | 17.0 | 0 | 0 |
| K3s | sweep | 100 | 3 | 5091.35 | 189.29 | 1.5 | 28.3 | 0 | 0 |
| K3s | sweep | 400 | 3 | 4690.31 | 943.24 | 8.1 | 126.3 | 0 | 0 |
| Kubernetes | heavy | 200 | 10 | 6198.96 | 274.89 | 6.2 | 41.7 | 0 | 0 |
| Kubernetes | normal | 10 | 10 | 5957.49 | 296.0 | 7.0 | 2.1 | 0 | 0 |
| Kubernetes | sweep | 1 | 3 | 2712.38 | 152.18 | 2.3 | 0.0 | 0 | 0 |
| Kubernetes | sweep | 50 | 3 | 6907.53 | 309.93 | 1.8 | 8.3 | 0 | 0 |
| Kubernetes | sweep | 100 | 3 | 6935.9 | 411.78 | 2.4 | 17.3 | 0 | 0 |
| Kubernetes | sweep | 400 | 3 | 6761.93 | 930.47 | 5.5 | 67.3 | 0 | 0 |
| MicroK8s | heavy | 200 | 10 | 8920.14 | 273.95 | 4.3 | 28.3 | 0 | 0 |
| MicroK8s | normal | 10 | 10 | 7456.16 | 346.16 | 6.5 | 1.5 | 0 | 0 |
| MicroK8s | sweep | 1 | 3 | 3055.26 | 358.96 | 4.7 | 0.0 | 0 | 0 |
| MicroK8s | sweep | 50 | 3 | 8498.47 | 1035.11 | 4.9 | 7.0 | 0 | 0 |
| MicroK8s | sweep | 100 | 3 | 7478.85 | 157.32 | 0.8 | 18.3 | 0 | 0 |
| MicroK8s | sweep | 400 | 3 | 7323.56 | 2701.87 | 14.9 | 75.0 | 0 | 0 |
| Nomad | heavy | 200 | 10 | 4641.71 | 147.88 | 4.5 | 55.5 | 0 | 0 |
| Nomad | normal | 10 | 10 | 4048.81 | 225.88 | 7.8 | 3.8 | 0 | 0 |
| Nomad | sweep | 1 | 3 | 1241.67 | 65.15 | 2.1 | 1.0 | 0 | 0 |
| Nomad | sweep | 50 | 3 | 4027.62 | 210.3 | 2.1 | 17.0 | 0 | 0 |
| Nomad | sweep | 100 | 3 | 4123.29 | 177.89 | 1.7 | 31.3 | 0 | 0 |
| Nomad | sweep | 400 | 3 | 4663.11 | 684.33 | 5.9 | 98.3 | 0 | 0 |
| Docker Swarm | heavy | 200 | 10 | 4470.84 | 123.4 | 3.9 | 55.2 | 0 | 0 |
| Docker Swarm | normal | 10 | 10 | 4272.54 | 193.12 | 6.3 | 3.1 | 0 | 0 |
| Docker Swarm | sweep | 1 | 3 | 1895.3 | 331.74 | 7.1 | 0.7 | 0 | 0 |
| Docker Swarm | sweep | 50 | 3 | 4283.5 | 283.79 | 2.7 | 14.0 | 0 | 0 |
| Docker Swarm | sweep | 100 | 3 | 4073.92 | 271.17 | 2.7 | 31.0 | 0 | 0 |
| Docker Swarm | sweep | 400 | 3 | 4193.9 | 966.04 | 9.3 | 120.7 | 0 | 0 |

## Crash recovery

| tool | crashes | recovery_mean_s | ci95 | min_s | max_s | probes_sent | probes_failed | failed_pct |
|---|---|---|---|---|---|---|---|---|
| K3s | 10 | 1.85 | 0.29 | 1.27 | 2.39 | 1497 | 0 | 0.0 |
| Kubernetes | 10 | 1.6 | 0.2 | 1.18 | 1.96 | 1500 | 3 | 0.2 |
| MicroK8s | 10 | 2.35 | 0.41 | 1.52 | 2.94 | 1422 | 2 | 0.14 |
| Nomad | 10 | 34.04 | 23.88 | 16.11 | 120.94 | 1500 | 0 | 0.0 |
| Docker Swarm | 10 | 5.82 | 0.03 | 5.75 | 5.88 | 1500 | 1 | 0.07 |

## Start-up, deploy and idle

| tool | metric | n | mean | ci95 | min | max |
|---|---|---|---|---|---|---|
| K3s | deploy_s | 10 | 3.88 | 1.68 | 2.08 | 10.17 |
| K3s | idle_cpu_pct | 1 | 0.8 |  | 0.8 | 0.8 |
| K3s | idle_mem_mb | 3 | 1106.47 | 2.72 | 1105.6 | 1107.7 |
| K3s | startup_s | 3 | 59.33 | 29.23 | 48.4 | 71.8 |
| Kubernetes | deploy_s | 10 | 3.07 | 1.29 | 2.29 | 8.18 |
| Kubernetes | idle_cpu_pct | 1 | 1.3 |  | 1.3 | 1.3 |
| Kubernetes | idle_mem_mb | 3 | 924.83 | 5.35 | 922.4 | 926.5 |
| Kubernetes | startup_s | 3 | 53.27 | 25.06 | 46.8 | 64.9 |
| MicroK8s | deploy_s | 10 | 2.26 | 0.3 | 1.39 | 2.95 |
| MicroK8s | idle_cpu_pct | 1 | 1.5 |  | 1.5 | 1.5 |
| MicroK8s | idle_mem_mb | 3 | 1295.97 | 2.24 | 1295.1 | 1296.9 |
| MicroK8s | startup_s | 3 | 30.37 | 1.76 | 29.6 | 31.0 |
| Nomad | deploy_s | 10 | 1.29 | 0.02 | 1.25 | 1.35 |
| Nomad | idle_cpu_pct | 1 | 0.4 |  | 0.4 | 0.4 |
| Nomad | idle_mem_mb | 3 | 179.73 | 1.22 | 179.4 | 180.3 |
| Nomad | startup_s | 3 | 4.2 | 0.0 | 4.2 | 4.2 |
| Docker Swarm | deploy_s | 10 | 1.28 | 0.02 | 1.25 | 1.36 |
| Docker Swarm | idle_cpu_pct | 1 | 0.1 |  | 0.1 | 0.1 |
| Docker Swarm | idle_mem_mb | 3 | 43.2 | 0.0 | 43.2 | 43.2 |
| Docker Swarm | startup_s | 3 | 0.67 | 0.14 | 0.6 | 0.7 |

## Memory and CPU by phase

| tool | phase | samples | tool_mem_mb | vm_cpu_pct |
|---|---|---|---|---|
| K3s | crash | 21 | 1181.2 | 2.9 |
| K3s | deploy | 7 | 1052.4 | 8.6 |
| K3s | heavy | 5 | 1169.2 | 13.3 |
| K3s | idle | 7 | 1108.3 | 1.6 |
| K3s | normal | 4 | 1153.6 | 8.9 |
| K3s | start | 24 | 595.5 | 14.4 |
| K3s | sweep | 5 | 1179.2 | 9.3 |
| Kubernetes | crash | 20 | 991.5 | 3.0 |
| Kubernetes | deploy | 6 | 842.3 | 7.3 |
| Kubernetes | heavy | 5 | 971.0 | 12.8 |
| Kubernetes | idle | 7 | 925.3 | 1.7 |
| Kubernetes | normal | 4 | 964.8 | 7.8 |
| Kubernetes | start | 23 | 307.6 | 9.6 |
| Kubernetes | sweep | 4 | 974.2 | 8.5 |
| MicroK8s | crash | 26 | 1433.7 | 4.9 |
| MicroK8s | deploy | 11 | 1093.6 | 8.5 |
| MicroK8s | heavy | 6 | 1420.6 | 11.4 |
| MicroK8s | idle | 8 | 1305.0 | 4.2 |
| MicroK8s | normal | 4 | 1393.3 | 9.3 |
| MicroK8s | start | 16 | 489.8 | 5.9 |
| MicroK8s | stop | 1 | 399.3 | 5.5 |
| MicroK8s | sweep | 5 | 1436.1 | 9.8 |
| Nomad | crash | 35 | 171.8 | 4.2 |
| Nomad | deploy | 10 | 128.2 | 7.6 |
| Nomad | heavy | 5 | 192.3 | 41.4 |
| Nomad | idle | 7 | 180.0 | 1.2 |
| Nomad | normal | 1 | 184.9 | 34.5 |
| Nomad | start | 4 | 20.9 | 0.7 |
| Nomad | stop | 1 | 129.6 | 3.4 |
| Nomad | sweep | 2 | 185.6 | 31.4 |
| Docker Swarm | crash | 18 | 40.8 | 2.4 |
| Docker Swarm | deploy | 8 | 10.5 | 5.0 |
| Docker Swarm | heavy | 4 | 46.8 | 24.0 |
| Docker Swarm | idle | 7 | 43.6 | 0.6 |
| Docker Swarm | normal | 1 | 45.7 | 24.7 |
| Docker Swarm | start | 3 | 0.0 | 0.6 |
| Docker Swarm | sweep | 3 | 45.7 | 22.1 |

