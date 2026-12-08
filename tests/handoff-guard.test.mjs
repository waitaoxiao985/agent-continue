import test from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const HOOK_PATH = path.resolve(__dirname, '..', 'hooks', 'handoff-guard.mjs');

function makeTempProject(handoffContent = '1. Status: ok\n') {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'ac-hook-proj-'));
  fs.writeFileSync(path.join(dir, 'HANDOFF.md'), handoffContent, 'utf8');
  return dir;
}

function runHook(payload, tmpStateDir) {
  const stdout = execFileSync(process.execPath, [HOOK_PATH], {
    input: JSON.stringify(payload),
    encoding: 'utf8',
    env: {
      ...process.env,
      HANDOFF_GUARD_TMPDIR: tmpStateDir,
    },
  });
  return JSON.parse(stdout.trim());
}

test('pure chat turn without edits never blocks Stop', () => {
  const proj = makeTempProject();
  const stateTmp = fs.mkdtempSync(path.join(os.tmpdir(), 'ac-hook-state-'));
  try {
    const res = runHook(
      {
        conversationId: 's-pure',
        hookEventName: 'Stop',
        cwd: proj,
        terminationReason: 'NO_TOOL_CALL',
        continuationActive: false,
      },
      stateTmp
    );
    assert.deepEqual(res, {});
  } finally {
    fs.rmSync(proj, { recursive: true, force: true });
    fs.rmSync(stateTmp, { recursive: true, force: true });
  }
});

test('editing memory/rule files only does not trigger Stop reminder', () => {
  const proj = makeTempProject();
  const stateTmp = fs.mkdtempSync(path.join(os.tmpdir(), 'ac-hook-state-'));
  try {
    runHook(
      {
        conversationId: 's-meta',
        hookEventName: 'PostToolUse',
        cwd: proj,
        toolCall: { name: 'edit_file', args: { Path: path.join(proj, 'TASKS.md') } },
      },
      stateTmp
    );
    const res = runHook(
      {
        conversationId: 's-meta',
        hookEventName: 'Stop',
        cwd: proj,
        terminationReason: 'NO_TOOL_CALL',
        continuationActive: false,
      },
      stateTmp
    );
    assert.deepEqual(res, {});
  } finally {
    fs.rmSync(proj, { recursive: true, force: true });
    fs.rmSync(stateTmp, { recursive: true, force: true });
  }
});

test('Antigravity code edit without HANDOFF update reminds once in project language and never loops', () => {
  const proj = makeTempProject('1. 进度：中文交接测试。\n');
  const stateTmp = fs.mkdtempSync(path.join(os.tmpdir(), 'ac-hook-state-'));
  try {
    runHook(
      {
        conversationId: 's-agy',
        hookEventName: 'PostToolUse',
        cwd: proj,
        toolCall: { name: 'edit_file', args: { Path: path.join(proj, 'src', 'index.ts') } },
      },
      stateTmp
    );

    const firstStop = runHook(
      {
        conversationId: 's-agy',
        hookEventName: 'Stop',
        cwd: proj,
        terminationReason: 'NO_TOOL_CALL',
        continuationActive: false,
      },
      stateTmp
    );
    assert.equal(firstStop.decision, 'continue');
    assert.match(firstStop.reason, /HANDOFF\.md/);
    assert.match(firstStop.reason, /检测到本轮修改/);

    const secondStop = runHook(
      {
        conversationId: 's-agy',
        hookEventName: 'Stop',
        cwd: proj,
        terminationReason: 'NO_TOOL_CALL',
        continuationActive: false,
      },
      stateTmp
    );
    assert.deepEqual(secondStop, {});
  } finally {
    fs.rmSync(proj, { recursive: true, force: true });
    fs.rmSync(stateTmp, { recursive: true, force: true });
  }
});

test('Claude Code code edit triggers block in English when HANDOFF.md is English, and clears after HANDOFF edit', () => {
  const proj = makeTempProject('1. Status: clean baseline.\n');
  const stateTmp = fs.mkdtempSync(path.join(os.tmpdir(), 'ac-hook-state-'));
  try {
    runHook(
      {
        session_id: 's-cc-1',
        hook_event_name: 'PostToolUse',
        cwd: proj,
        tool_name: 'Edit',
        tool_input: { file_path: 'src/app.ts' },
      },
      stateTmp
    );
    const blocked = runHook(
      {
        session_id: 's-cc-1',
        hook_event_name: 'Stop',
        cwd: proj,
        stop_hook_active: false,
      },
      stateTmp
    );
    assert.equal(blocked.decision, 'block');
    assert.match(blocked.reason, /Detected project edits/);

    runHook(
      {
        session_id: 's-cc-2',
        hook_event_name: 'PostToolUse',
        cwd: proj,
        tool_name: 'Write',
        tool_input: { file_path: 'src/app.ts' },
      },
      stateTmp
    );
    runHook(
      {
        session_id: 's-cc-2',
        hook_event_name: 'PostToolUse',
        cwd: proj,
        tool_name: 'Edit',
        tool_input: { file_path: 'HANDOFF.md' },
      },
      stateTmp
    );
    const allowed = runHook(
      {
        session_id: 's-cc-2',
        hook_event_name: 'Stop',
        cwd: proj,
        stop_hook_active: false,
      },
      stateTmp
    );
    assert.deepEqual(allowed, {});
  } finally {
    fs.rmSync(proj, { recursive: true, force: true });
    fs.rmSync(stateTmp, { recursive: true, force: true });
  }
});

test('projects without HANDOFF.md are untouched', () => {
  const proj = fs.mkdtempSync(path.join(os.tmpdir(), 'ac-hook-noproj-'));
  const stateTmp = fs.mkdtempSync(path.join(os.tmpdir(), 'ac-hook-state-'));
  try {
    runHook(
      {
        session_id: 's-none',
        hook_event_name: 'PostToolUse',
        cwd: proj,
        tool_name: 'Write',
        tool_input: { file_path: path.join(proj, 'main.py') },
      },
      stateTmp
    );
    const res = runHook(
      {
        session_id: 's-none',
        hook_event_name: 'Stop',
        cwd: proj,
        stop_hook_active: false,
      },
      stateTmp
    );
    assert.deepEqual(res, {});
  } finally {
    fs.rmSync(proj, { recursive: true, force: true });
    fs.rmSync(stateTmp, { recursive: true, force: true });
  }
});
