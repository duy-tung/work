# Checking a performance number

Answer each question with evidence from a run before reporting latency, throughput or memory.

1. **What limits it?** Name the limiter: GPU compute, GPU memory bandwidth, CPU preprocessing (video decode, resize), the network, or the load generator itself. Profile in a run you do not report.
2. **Was each side tuned the same?** Same engine and version, precision, batch size, max tokens, video length and fps, warm or cold cache. Different settings compare configurations, not models.
3. **Does it break a limit?** Compare tokens or frames per second with what the GPU can do. A result past the hardware limit measured a cache, a no-op or a bug.
4. **Did it error?** Count non-success responses, truncated outputs and timeouts. Rejections are fast.
5. **Does it reproduce?** At least 5 runs per side, alternating. Report median and range. A gap inside the range is no difference.
6. **Does it matter?** Report the end-to-end time a caller waits, with realistic inputs, next to any micro number.
7. **Did the work happen?** Confirm the output was produced and has the expected size and content inside the timed region.

Report: the number with its unit, run count, range and limiter, for example "p50 2.4 s to 1.9 s for a 10 s clip at 4 fps, median of 7 runs, range 1.8 to 2.0 s, bound by GPU compute".
