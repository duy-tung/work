---
name: tdd
description: Red-green test-driven development at established or agreed test boundaries. Use when building or fixing behaviour test-first, writing a regression test, or deciding where a test belongs.
license: MIT
---

# TDD

Make the red-green loop produce tests worth keeping. Read the relevant GLOSSARY.md first if it exists, following GLOSSARY-MAP.md when present, so test names use the project's words.

## Seams

A **seam** is the public boundary where you observe behaviour without reaching inside. Tests live at seams, never against internals.

Reuse the boundary agreed in the spec or ticket, or the existing public test boundary when it already proves the same behaviour. If choosing a new boundary changes coverage or acceptance, explain what it catches and misses and agree on it before writing the test.

## The loop

1. **Red.** Pick one behaviour at the chosen seam. Group related cases of the same rule in a focused run, for example several invalid inputs to one validator. Confirm the intended failure for each new regression. Resolve unexpected passes and unrelated failures before changing production code.
2. **Green.** Implement just that behaviour. Run the group together and confirm every case passes.
3. Repeat for the next behaviour. Let each **vertical slice** guide the next. Reuse captured output and exit status for unchanged inputs, code and environment. Rerun for missing evidence, required independent checks or changes.

After the loop, inspect your diff and refactor as needed. Rerun affected tests.

## A good test

- Checks behaviour through the public interface, and survives a refactor that keeps the behaviour.
- Takes its expected value from an independent source: a known literal, a worked example, the spec. An expected value recomputed the way the code computes it passes by construction.
- Mocks only system boundaries: external APIs, time, randomness, sometimes the database or file system. Your own modules run for real.
- Prevents **mock drift**. Check each simulated response, error and side effect against a sanitized recording, the provider’s versioned contract or a contract test. When the evidence is missing, flag the assumption and verify at the boundary before relying on the result.

Examples, good and bad, and how to design for mocking: [references/tests.md](references/tests.md).

## When a test is impractical

If the only possible test needs broad harness setup, brittle mocks, production-only state or slow end-to-end infrastructure, use the closest executable check instead (a script, a CLI call, a drive through the `verify-<app>` skill) and say why. No test beats a bad test.

Keep every assertion as strong as the intended behaviour. When a test and the code disagree, fix whichever one is wrong about the intended behaviour, and say which.

## Report

Name the test, and paste its failing output before the change and its passing output after. If you could not show the failure, say why and name the check you used instead.
