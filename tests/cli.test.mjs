import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const CLI_PATH = path.resolve(__dirname, '..', 'bin', 'cli.mjs');

function runCli(args, homeDir, cwd = process.cwd()) {
  return execFileSync(process.execPath, [CLI_PATH, ...args], {
    cwd,
    encoding: 'utf8',
    env: {
      ...process.env,
      AGENT_CONTINUE_HOME: homeDir,
    },
  });
}

test('install merges hooks safely without destroying existing user config, doctor passes, and uninstall cleans up', () => {
  const fakeHome = fs.mkdtempSync(path.join(os.tmpdir(), 'ac-cli-home-'));
  try {
    const claudeDir = path.join(fakeHome, '.claude');
    fs.mkdirSync(claudeDir, { recursive: true });
    fs.writeFileSync(
      path.join(claudeDir, 'settings.json'),
      JSON.stringify({ model: 'custom-model', hooks: { PreToolUse: [{ matcher: 'Bash', hooks: [] }] } }),
      'utf8'
    );

    runCli(['install', '--with-hooks'], fakeHome);

    assert.ok(fs.existsSync(path.join(fakeHome, '.agents', 'skills', 'continue', 'SKILL.md')));
    assert.ok(fs.existsSync(path.join(fakeHome, '.gemini', 'config', 'skills', 'continue', 'SKILL.md')));
    assert.ok(fs.existsSync(path.join(fakeHome, '.claude', 'skills', 'continue', 'SKILL.md')));
    assert.ok(fs.existsSync(path.join(fakeHome, '.codex', 'skills', 'continue', 'SKILL.md')));
    assert.ok(fs.existsSync(path.join(fakeHome, '.agents', 'hooks', 'handoff-guard.mjs')));

    const claudeCfg = JSON.parse(fs.readFileSync(path.join(claudeDir, 'settings.json'), 'utf8'));
    assert.equal(claudeCfg.model, 'custom-model');
    assert.equal(claudeCfg.hooks.PreToolUse.length, 1);
    assert.equal(claudeCfg.hooks.Stop.length, 1);

    const agyHooks = JSON.parse(fs.readFileSync(path.join(fakeHome, '.gemini', 'config', 'hooks.json'), 'utf8'));
    assert.ok(agyHooks['handoff-guard']);

    const docOut = runCli(['doctor'], fakeHome);
    assert.match(docOut, /Canonical skill: OK/);
    assert.match(docOut, /handoff-guard=ENABLED/);

    runCli(['uninstall'], fakeHome);
    assert.equal(fs.existsSync(path.join(fakeHome, '.agents', 'skills', 'continue')), false);
    assert.equal(fs.existsSync(path.join(fakeHome, '.agents', 'hooks', 'handoff-guard.mjs')), false);

    const claudeAfter = JSON.parse(fs.readFileSync(path.join(claudeDir, 'settings.json'), 'utf8'));
    assert.equal(claudeAfter.model, 'custom-model');
    assert.equal(claudeAfter.hooks.PreToolUse.length, 1);
    assert.equal(claudeAfter.hooks.Stop, undefined);
  } finally {
    fs.rmSync(fakeHome, { recursive: true, force: true });
  }
});

test('init --obsidian links root and docs/ memory files and preserves existing AGENTS.md rules', () => {
  const fakeHome = fs.mkdtempSync(path.join(os.tmpdir(), 'ac-cli-home2-'));
  const projDir = fs.mkdtempSync(path.join(os.tmpdir(), 'ac-cli-proj-'));
  try {
    fs.writeFileSync(path.join(projDir, 'AGENTS.md'), '# My Repo\n\n- Keep strict types.\n', 'utf8');
    runCli(['install', '--with-hooks'], fakeHome);
    runCli(['init', projDir, '--obsidian', '--lang', 'zh'], fakeHome);

    const agentsText = fs.readFileSync(path.join(projDir, 'AGENTS.md'), 'utf8');
    assert.match(agentsText, /跨 Agent 交接/);
    assert.match(agentsText, /Keep strict types\./);

    assert.equal(fs.readFileSync(path.join(projDir, 'CLAUDE.md'), 'utf8').trim(), '规则详见 AGENTS.md。');
    assert.ok(fs.existsSync(path.join(projDir, 'docs', 'INDEX.md')));

    for (const f of ['CONTEXT.md', 'TASKS.md', 'HANDOFF.md']) {
      const rootStat = fs.statSync(path.join(projDir, f));
      const docsStat = fs.statSync(path.join(projDir, 'docs', f));
      assert.equal(rootStat.ino, docsStat.ino);
    }

    const docOut = runCli(['doctor', projDir], fakeHome);
    assert.match(docOut, /Link \[HANDOFF\.md <-> docs\/HANDOFF\.md\]: SYNCED/);
  } finally {
    fs.rmSync(fakeHome, { recursive: true, force: true });
    fs.rmSync(projDir, { recursive: true, force: true });
  }
});

test('install --no-hooks skips hook files and init --obsidian migrates existing root HANDOFF.md', () => {
  const fakeHome = fs.mkdtempSync(path.join(os.tmpdir(), 'ac-cli-home3-'));
  const projDir = fs.mkdtempSync(path.join(os.tmpdir(), 'ac-cli-proj3-'));
  try {
    runCli(['--no-hooks'], fakeHome);
    assert.ok(fs.existsSync(path.join(fakeHome, '.agents', 'skills', 'continue', 'SKILL.md')));
    assert.equal(fs.existsSync(path.join(fakeHome, '.agents', 'hooks', 'handoff-guard.mjs')), false);

    fs.writeFileSync(path.join(projDir, 'HANDOFF.md'), '1. Status: custom existing handoff.\n', 'utf8');
    runCli(['init', projDir, '--obsidian', '--lang', 'en'], fakeHome);

    const docsHandoff = fs.readFileSync(path.join(projDir, 'docs', 'HANDOFF.md'), 'utf8');
    assert.match(docsHandoff, /custom existing handoff/);
    const rootStat = fs.statSync(path.join(projDir, 'HANDOFF.md'));
    const docsStat = fs.statSync(path.join(projDir, 'docs', 'HANDOFF.md'));
    assert.equal(rootStat.ino, docsStat.ino);
  } finally {
    fs.rmSync(fakeHome, { recursive: true, force: true });
    fs.rmSync(projDir, { recursive: true, force: true });
  }
});
