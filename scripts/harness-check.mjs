#!/usr/bin/env node
// Load the skills with real harnesses and check what each one shows the model.
//
// Setup, once:  npm install --no-save @earendil-works/pi-coding-agent@1.10.0 @openai/codex@0.179.0
// Run:          node scripts/harness-check.mjs [--require]
//
// Pi: every skill loads with no diagnostics, and the system prompt lists exactly the model-invoked skills.
// Codex: the plugin installs from .claude-plugin/, and the prompt lists exactly the model-invoked skills.
// A harness that is not installed is skipped, unless --require is given.

import { execFileSync } from "node:child_process";
import { existsSync, mkdirSync, mkdtempSync, readdirSync, readFileSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const root = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const requireAll = process.argv.includes("--require");
const skillsDir = join(root, "skills");
const problems = [];

const names = readdirSync(skillsDir, { withFileTypes: true })
  .filter((d) => d.isDirectory() && !d.name.startsWith("."))
  .map((d) => d.name)
  .sort();
const modelInvoked = names.filter((n) => {
  const fm = readFileSync(join(skillsDir, n, "SKILL.md"), "utf8").split("\n---\n")[0];
  return !/^disable-model-invocation:\s*true\s*$/m.test(fm);
});
const plugin = JSON.parse(readFileSync(join(root, ".claude-plugin", "plugin.json"), "utf8"));
const market = JSON.parse(readFileSync(join(root, ".claude-plugin", "marketplace.json"), "utf8"));

function same(label, got, want) {
  const g = [...new Set(got)].sort().join(", ");
  const w = [...want].sort().join(", ");
  if (g === w) console.log(`  ok   ${label}: ${got.length}`);
  else problems.push(`${label}: got [${g}], want [${w}]`);
}

function findPackage(...parts) {
  for (const base of [process.cwd(), root]) {
    const p = join(base, "node_modules", ...parts);
    if (existsSync(p)) return p;
  }
  return null;
}

function skip(what) {
  if (requireAll) problems.push(`${what} is not installed`);
  else console.log(`  skip ${what} is not installed`);
}

// Pi
const piSkills = findPackage("@earendil-works", "pi-coding-agent", "dist", "core", "skills.js");
console.log("Pi");
if (!piSkills) skip("@earendil-works/pi-coding-agent");
else {
  const { loadSkillsFromDir, formatSkillsForPrompt } = await import(pathToFileURL(piSkills).href);
  const { skills, diagnostics } = loadSkillsFromDir({ dir: skillsDir, source: "check" });
  same("skills loaded", skills.map((s) => s.name), names);
  for (const d of diagnostics) problems.push(`Pi diagnostic: ${d.type} ${d.message} (${d.path})`);
  const prompt = formatSkillsForPrompt(skills, "read");
  same("skills in the system prompt", [...prompt.matchAll(/<name>([^<]+)<\/name>/g)].map((m) => m[1]), modelInvoked);
}

// Codex
const codex = findPackage(".bin", "codex");
console.log("Codex");
if (!codex) skip("@openai/codex");
else {
  const home = mkdtempSync(join(tmpdir(), "codex-home-"));
  const env = { ...process.env, HOME: home, CODEX_HOME: join(home, ".codex") };
  mkdirSync(env.CODEX_HOME);
  const run = (...args) => execFileSync(codex, args, { env, cwd: home, encoding: "utf8", stdio: ["ignore", "pipe", "pipe"] });
  try {
    run("plugin", "marketplace", "add", root);
    run("plugin", "add", `${plugin.name}@${market.name}`);
    const cache = join(home, ".codex", "plugins", "cache", market.name, plugin.name, plugin.version, "skills");
    same("skills installed", existsSync(cache) ? readdirSync(cache) : [], names);
    const prompt = run("debug", "prompt-input").replace(/\\n/g, "\n");
    const listed = [...prompt.matchAll(new RegExp(`^- ${plugin.name}:([a-z0-9-]+):`, "gm"))].map((m) => m[1]);
    same("skills in the prompt", listed, modelInvoked);
  } catch (e) {
    const lines = String(e.stderr || e.message).split("\n").filter((l) => l.trim() && !/^\s*\d+: |backtrace|^WARNING/i.test(l));
    problems.push(`Codex: ${lines.slice(0, 3).join(" ")}`);
  } finally {
    rmSync(home, { recursive: true, force: true });
  }
}

if (problems.length) {
  console.log(`${problems.length} problem(s):`);
  for (const p of problems) console.log(`  - ${p}`);
  process.exit(1);
}
console.log("harnesses agree with the frontmatter");
