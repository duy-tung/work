# Test angles by layer

Pick the layer the term belongs to, then offer the angles that fit.

| Layer | Usual angles |
|---|---|
| Data in and curation | counts in and out of each filter step with the reason for each drop; schema of metadata, fps, resolution and length; duplicates; leakage between train and test splits; a random sample reviewed by a person |
| Synthetic data | the control map is respected (edges, depth and objects stay in place); the original labels still match; diversity of weather, light and camera; artefacts such as objects vanishing, warping or flicker |
| Model quality after post-training | a project golden set run on every checkpoint; public benchmarks as reference only; a judge model calibrated against human labels; skills the base model had are not lost |
| Inference service | request and response contract; bad inputs; latency, throughput and GPU memory against video length; quality loss when lowering numeric precision (for example 16-bit to 8-bit or 4-bit); health checks and version upgrades |
| Regression on random outputs | fixed seeds where possible, N runs where not; compare score distributions, not single outputs; the acceptance threshold written in the test; every output stored with checkpoint, config and seed |
| Robot and simulation | success rate over many episodes with a confidence interval; collisions, joint limits, emergency stops; edge scenarios such as unknown objects, bad light, occlusion; simulation compared with real robot logs |
