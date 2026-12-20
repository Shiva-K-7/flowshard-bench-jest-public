# flowshard-bench-jest-public
Reproducible CI benchmark harness against pinned open-source Jest; no Flowshard engine source.

## December 20, 2026 — matched CI results

The benchmark uses the same pinned Jest source across runs. All listed runs succeeded. The 4×4 control uses four GitHub-hosted Linux runners with four Jest workers per runner. The experiment removes a serial preparation job that installed dependencies, built Jest and discovered test suites before starting the test matrix. Each test job already performs the required build; shard 1 now discovers the manifest concurrently, and the final verifier checks coverage. The planned workflows consume a static assignment generated privately, not planner implementation code or a hosted planning API.

Wall time is earliest job start to latest job finish (excluding initial dispatch queue). Runner seconds sum all job durations, including setup, tests, artifact transfer, and verification; minutes are seconds divided by 60, not invoiced or rounded billing minutes. All listed comparison runners use the same runner class.

| Successful run | Workflow | Wall (s) | Runner (s) | Runner (min) |
|---|---|---:|---:|---:|
| [50650066450](https://github.com/Shiva-K-7/flowshard-bench-jest-public/actions/runs/50650066450) | Original native 4×4 | 235 | 613 | 10.22 |
| [50650848188](https://github.com/Shiva-K-7/flowshard-bench-jest-public/actions/runs/50650848188) | Original native 4×4 | 212 | 546 | 9.10 |
| [50692586349](https://github.com/Shiva-K-7/flowshard-bench-jest-public/actions/runs/50692586349) | Parallel discovery native 4×4 | 157 | 541 | 9.02 |
| [50693267413](https://github.com/Shiva-K-7/flowshard-bench-jest-public/actions/runs/50693267413) | Parallel discovery native 4×4 | 202 | 508 | 8.47 |
| [50692586163](https://github.com/Shiva-K-7/flowshard-bench-jest-public/actions/runs/50692586163) | Parallel discovery planned 4×4 | 181 | 542 | 9.03 |
| [50693267462](https://github.com/Shiva-K-7/flowshard-bench-jest-public/actions/runs/50693267462) | Parallel discovery planned 4×4 | 189 | 598 | 9.97 |
| [50693267505](https://github.com/Shiva-K-7/flowshard-bench-jest-public/actions/runs/50693267505) | Parallel discovery native 4×2 (exploratory) | 204 | 675 | 11.25 |
| [50693778307](https://github.com/Shiva-K-7/flowshard-bench-jest-public/actions/runs/50693778307) | Parallel discovery native 4×3 (exploratory) | 172 | 579 | 9.65 |

| Comparison (two runs per arm) | Mean wall (s) | Mean runner (s) |
|---|---:|---:|
| Original native | 223.5 | 579.5 |
| Parallel discovery native | 179.5 | 524.5 |
| Parallel discovery planned | 185.0 | 570.0 |

Parallel discovery reduced the observed native mean wall by **19.7%** and cumulative runner time by **9.5%**. This is a workflow improvement, not evidence that the private planner outperforms native Jest sharding. On the improved matched control, static planning was 3.1% slower on wall time and consumed 8.7% more runner time. The recommendation for this workload is native 4×4; the two other worker-count experiments are single runs, not statistically robust comparisons. The 4×3 result traded lower wall time against higher runner time compared with the improved 4×4 mean; the 4×2 configuration consumed more of both.

### Coverage check

For the first original native run and all six parallel-discovery runs, the downloaded evidence artifacts independently showed 555 unique suites, 6,349 passed tests and 280 upstream pending tests (6,629 test definitions). The multiset of (suite path, test name, outcome) matched after normalizing variable property-test seed suffixes and one generated timestamp parameter label. The normalized identity hash (SHA-256 of the compact JSON sorted multiset) was `4dc0fe892f9fe306ca587293061361216379386500f51cf232a16dd463a0d53e` for each of these seven runs. This is a coverage/outcome check, not evidence of identical randomized inputs. Each run has public job logs and evidence ZIPs.

Small samples and shared runner variance limit generalization. No hosted planning API end-to-end gain is claimed. No private engine source is stored in this benchmark.
