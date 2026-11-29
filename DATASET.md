# The KubeChaos dataset

KubeChaos runs the same web app on five container orchestrators (Kubernetes, K3s, MicroK8s,
Docker Swarm and Nomad) and saves every single measurement it takes. This page describes the
files and columns. All files are plain CSV with a header row and can be opened in Excel,
pandas or R.

Every run of `python3 kubechaos.py run` writes the files into `results/dataset/`. At the end of
the run it also writes a short `README.md` with the row counts and packs the whole folder into
`results/kubechaos_dataset_<run_id>.zip`.

## How the data is collected

| Step | What happens | Repeats (default) |
|---|---|---|
| Start-up | the orchestrator is started from nothing and timed (a warm-up start comes first) | 3 |
| Deploy | 3 copies of `nginxdemos/hello:plain-text` are deployed and timed | 10 |
| Idle | memory of the tool and CPU of the machine are read while nothing runs | 3 readings |
| Normal load | ApacheBench sends 5,000 requests, 10 at a time | 10 |
| Heavy load | ApacheBench sends 20,000 requests, 200 at a time | 10 |
| Concurrency sweep | 5,000 requests at 1, 50, 100 and 400 at a time | 3 each |
| Crash | a probe sends 150 requests (one every 0.1 s), one copy is killed after 2 s | 10 |
| Resources | tool memory, machine memory and machine CPU every 10 s during all steps | continuous |

Traffic always goes through each tool's own load balancing. For the Kubernetes family the load
client runs as a pod inside the cluster and calls the Service, for Swarm it calls the published
port, and for Nomad it calls an NGINX load balancer in front of the 3 copies.

## Files and columns

Every file starts with `run_id` (the date and time the run started, for example
`20261127-150000`) and `tool` (`kind` = Kubernetes, `k3s`, `microk8s`, `swarm`, `nomad`).

### requests.csv, one row per HTTP request (the largest file)

| Column | Meaning |
|---|---|
| test | `normal`, `heavy` or `sweep` |
| rep | repeat number of that test |
| concurrency | requests in flight at the same time (`-c` of ApacheBench) |
| requests_in_test | requests in that test (5,000 or 20,000) |
| req_index | position of the request, ordered by start time |
| start_epoch_s | when the request started, Unix time in whole seconds |
| connect_ms | time to open the TCP connection |
| processing_ms | time from connection to the full response |
| total_ms | connect + processing, the latency the user feels |
| wait_ms | time waiting for the first byte of the response |

These come from ApacheBench `-g`. Requests that failed or timed out are not listed here; they
are counted in `load_tests.csv`.

### load_tests.csv, one row per ApacheBench run

| Column | Meaning |
|---|---|
| test, rep, concurrency, requests_in_test | as above |
| started_at | local time the run started |
| duration_s | time ApacheBench needed for all requests |
| rps | requests per second |
| mean_ms | mean time per request |
| p50_ms, p90_ms, p95_ms, p99_ms, max_ms | latency percentiles (ApacheBench, whole ms) |
| complete | requests that got a response |
| failed | failed requests plus non-2xx responses (or requests not finished if ab stopped early) |
| transfer_kb_s | data received per second |

### crash_probes.csv, one row per probe request during a crash test

| Column | Meaning |
|---|---|
| rep | crash test number |
| probe_index | 1 to 150 |
| http_code | HTTP status, `000` means no answer within 1 s |
| ok | 1 if the code was 200, else 0 |
| time_ms | how long the probe request took |
| approx_elapsed_s | seconds since the probe started (sum of request times plus 0.1 s pauses) |
| after_kill | 1 if the probe was sent after the copy was killed |

### crash_events.csv, one row per crash test

| Column | Meaning |
|---|---|
| rep | crash test number |
| kill_at_s | seconds after the probe started when the copy was killed |
| recovery_s | seconds until a new copy was running and 3 copies were ready again |
| probes_sent, probes_failed, failed_pct | probe results for this crash |
| load_balancer | whether traffic went through a load balancer |

### lifecycle.csv, one row per start-up, deploy or idle reading

| Column | Meaning |
|---|---|
| metric | `startup_s`, `deploy_s`, `idle_mem_mb` or `idle_cpu_pct` |
| rep | repeat number |
| value | the measured value |

### resources.csv, one row every 10 seconds

| Column | Meaning |
|---|---|
| phase | what was running (`start`, `deploy`, `idle`, `normal`, `heavy`, `sweep`, `crash`, `stop`) |
| timestamp | local time of the reading |
| elapsed_s | seconds since this tool's tests began |
| tool_mem_mb | memory of the orchestrator and the 3 copies |
| vm_mem_mb | memory used by the whole Linux machine (WSL2 VM) |
| vm_cpu_pct | CPU use of the whole machine over the last 10 s |

For Docker Swarm, `tool_mem_mb` covers the app copies only, because the Swarm manager runs
inside the Docker engine and cannot be measured on its own.

### environment.json

CPU model, cores, memory, kernel, Python, Docker and tool versions, images used and the
settings of the run.

## Analysis

`python3 analyze_dataset.py results/dataset` prints summary tables and draws the figures used
in the paper (needs pandas and matplotlib: `pip install pandas matplotlib`).

## Licence and citation

The dataset is released under the same MIT licence as the code. If you use it, please cite
KubeChaos (see `CITATION.cff`).
