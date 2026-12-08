import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import crypto from 'node:crypto';

const IS_WINDOWS = process.platform === 'win32';

const IGNORED_META_REL_PATHS = new Set([
  'agents.md',
  'claude.md',
  'gemini.md',
  'context.md',
  'tasks.md',
  'handoff.md',
  'how-to-use.md',
  'docs/context.md',
  'docs/tasks.md',
  'docs/handoff.md',
  'docs/index.md',
]);

function normalizeKey(p) {
  const normalized = path.resolve(p).replace(/\\/g, '/');
  return IS_WINDOWS ? normalized.toLowerCase() : normalized;
}

function normalizeRel(rootDir, targetPath) {
  const rel = path.relative(rootDir, targetPath).replace(/\\/g, '/');
  return IS_WINDOWS ? rel.toLowerCase() : rel;
}

function writeJsonAndExit(obj) {
  process.stdout.write(`${JSON.stringify(obj)}\n`);
  process.exit(0);
}

function readStdinJson() {
  try {
    const raw = fs.readFileSync(0, 'utf8').trim();
    if (!raw) return null;
    return JSON.parse(raw);
  } catch {
    return null;
  }
}

function findProjectRoot(startDir) {
  if (!startDir) return null;
  let dir = path.resolve(startDir);
  while (true) {
    const rootHandoff = path.join(dir, 'HANDOFF.md');
    if (fs.existsSync(rootHandoff)) {
      return { rootDir: dir, handoffPath: rootHandoff };
    }
    const docsHandoff = path.join(dir, 'docs', 'HANDOFF.md');
    if (fs.existsSync(docsHandoff)) {
      return { rootDir: dir, handoffPath: docsHandoff };
    }
    const parent = path.dirname(dir);
    if (parent === dir) return null;
    dir = parent;
  }
}

function getStateFile(sessionId, rootDir) {
  const key = `${sessionId}::${normalizeKey(rootDir)}`;
  const hash = crypto.createHash('sha1').update(key).digest('hex').slice(0, 16);
  const baseTmp = process.env.HANDOFF_GUARD_TMPDIR || os.tmpdir();
  const dir = path.join(baseTmp, 'agent-handoff-guard');
  return { dir, file: path.join(dir, `${hash}.json`) };
}

function loadState(statePath) {
  try {
    return JSON.parse(fs.readFileSync(statePath, 'utf8'));
  } catch {
    return {};
  }
}

function saveState(stateDir, stateFile, nextState) {
  fs.mkdirSync(stateDir, { recursive: true });
  fs.writeFileSync(stateFile, JSON.stringify(nextState), 'utf8');
}

function extractEditedPath(payload) {
  const args = payload.toolCall?.args || payload.tool_input || {};
  return args.Path || args.TargetFile || args.file_path || args.path || '';
}

function isHandoffRel(rel) {
  const lower = rel.toLowerCase();
  return lower === 'handoff.md' || lower === 'docs/handoff.md';
}

function isIgnoredMetaRel(rel) {
  return IGNORED_META_REL_PATHS.has(rel.toLowerCase());
}

function pickReminderMessage(handoffPath) {
  const forced = (process.env.HANDOFF_GUARD_LANG || '').toLowerCase();
  let useZh = forced === 'zh';
  if (!forced) {
    try {
      const content = fs.readFileSync(handoffPath, 'utf8');
      useZh = /[\u4e00-\u9fff]/.test(content);
    } catch {
      useZh = false;
    }
  }
  if (useZh) {
    return '检测到本轮修改了项目文件，但尚未更新 HANDOFF.md。请按 AGENTS.md 原地更新 HANDOFF.md（严格 ≤300 字，勿破坏与 docs/ 的链接）和 TASKS.md 后再结束回复。';
  }
  return 'Detected project edits in this turn without updating HANDOFF.md. Per AGENTS.md, update HANDOFF.md (<= 120 words, edit in-place to preserve docs/ links) and TASKS.md before finishing.';
}

function main() {
  const payload = readStdinJson();
  if (!payload || typeof payload !== 'object') {
    writeJsonAndExit({});
  }

  const eventName = payload.hookEventName || payload.hook_event_name || '';
  const sessionId = payload.conversationId || payload.session_id || 'default';
  const cwd = payload.cwd || payload.workspacePaths?.[0] || process.cwd();

  if (eventName === 'PostToolUse') {
    if (payload.error) writeJsonAndExit({});
    const rawPath = extractEditedPath(payload);
    if (!rawPath || typeof rawPath !== 'string') writeJsonAndExit({});

    const absPath = path.isAbsolute(rawPath) ? path.resolve(rawPath) : path.resolve(cwd, rawPath);
    const project = findProjectRoot(path.dirname(absPath)) || findProjectRoot(cwd);
    if (!project) writeJsonAndExit({});

    const rel = normalizeRel(project.rootDir, absPath);
    if (!rel || rel.startsWith('..') || path.isAbsolute(rel)) {
      writeJsonAndExit({});
    }

    const { dir, file } = getStateFile(sessionId, project.rootDir);
    const prev = loadState(file);

    if (isHandoffRel(rel)) {
      saveState(dir, file, {
        ...prev,
        pendingCodeEdits: false,
        handoffUpdatedAt: Date.now(),
      });
    } else if (!isIgnoredMetaRel(rel)) {
      saveState(dir, file, {
        ...prev,
        pendingCodeEdits: true,
        lastCodeEditAt: Date.now(),
        lastEditedFile: rel,
      });
    }

    writeJsonAndExit({});
  }

  if (eventName === 'Stop') {
    const isAgy =
      Object.prototype.hasOwnProperty.call(payload, 'conversationId') ||
      Object.prototype.hasOwnProperty.call(payload, 'continuationActive') ||
      Object.prototype.hasOwnProperty.call(payload, 'terminationReason');

    if (payload.continuationActive === true || payload.stop_hook_active === true) {
      writeJsonAndExit({});
    }
    if (isAgy && payload.terminationReason && payload.terminationReason !== 'NO_TOOL_CALL') {
      writeJsonAndExit({});
    }

    const project = findProjectRoot(cwd);
    if (!project) writeJsonAndExit({});

    const { dir, file } = getStateFile(sessionId, project.rootDir);
    const state = loadState(file);
    if (!state.pendingCodeEdits) {
      writeJsonAndExit({});
    }

    try {
      const mtimeMs = fs.statSync(project.handoffPath).mtimeMs;
      if (mtimeMs >= (state.lastCodeEditAt || 0)) {
        saveState(dir, file, {
          ...state,
          pendingCodeEdits: false,
          handoffUpdatedAt: mtimeMs,
        });
        writeJsonAndExit({});
      }
    } catch {
      // Fall through to remind update if stat fails
    }

    saveState(dir, file, {
      ...state,
      pendingCodeEdits: false,
      lastRemindedAt: Date.now(),
    });

    writeJsonAndExit({
      decision: isAgy ? 'continue' : 'block',
      reason: pickReminderMessage(project.handoffPath),
    });
  }

  writeJsonAndExit({});
}

main();
