#!/usr/bin/env node
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const REPO_ROOT = path.resolve(__dirname, '..');
const PKG_VERSION = JSON.parse(
  fs.readFileSync(path.join(REPO_ROOT, 'package.json'), 'utf8')
).version;

function getHomeDir() {
  return process.env.AGENT_CONTINUE_HOME || os.homedir();
}

function getDefaultSkillTargets(homeDir) {
  const targets = [
    { name: 'antigravity', path: path.join(homeDir, '.gemini', 'config', 'skills', 'continue'), always: true },
    { name: 'claude', path: path.join(homeDir, '.claude', 'skills', 'continue'), always: true },
    { name: 'codex', path: path.join(homeDir, '.codex', 'skills', 'continue'), always: true },
    { name: 'cursor', path: path.join(homeDir, '.cursor', 'skills', 'continue'), probe: path.join(homeDir, '.cursor') },
    { name: 'windsurf', path: path.join(homeDir, '.codeium', 'windsurf', 'skills', 'continue'), probe: path.join(homeDir, '.codeium', 'windsurf') },
    { name: 'openclaw', path: path.join(homeDir, '.openclaw', 'skills', 'continue'), probe: path.join(homeDir, '.openclaw') },
  ];
  return targets;
}

function removeExistingPath(targetPath) {
  try {
    const stat = fs.lstatSync(targetPath);
    if (stat.isSymbolicLink()) {
      fs.unlinkSync(targetPath);
    } else if (stat.isDirectory()) {
      fs.rmSync(targetPath, { recursive: true, force: true });
    } else {
      fs.unlinkSync(targetPath);
    }
  } catch (err) {
    if (err.code !== 'ENOENT') throw err;
  }
}

function copyDirRecursive(srcDir, destDir) {
  fs.mkdirSync(destDir, { recursive: true });
  for (const entry of fs.readdirSync(srcDir, { withFileTypes: true })) {
    const srcPath = path.join(srcDir, entry.name);
    const destPath = path.join(destDir, entry.name);
    if (entry.isDirectory()) {
      copyDirRecursive(srcPath, destPath);
    } else if (entry.isFile() || entry.isSymbolicLink()) {
      fs.copyFileSync(srcPath, destPath);
    }
  }
}

function linkOrCopyDir(srcDir, destDir) {
  fs.mkdirSync(path.dirname(destDir), { recursive: true });
  removeExistingPath(destDir);
  if (process.platform === 'win32') {
    try {
      fs.symlinkSync(srcDir, destDir, 'junction');
      return 'junction';
    } catch {
      copyDirRecursive(srcDir, destDir);
      return 'copy';
    }
  }
  try {
    fs.symlinkSync(srcDir, destDir, 'dir');
    return 'symlink';
  } catch {
    copyDirRecursive(srcDir, destDir);
    return 'copy';
  }
}

function readJsonSafe(filePath, fallback = {}) {
  if (!fs.existsSync(filePath)) return { exists: false, data: fallback };
  const raw = fs.readFileSync(filePath, 'utf8').trim();
  if (!raw) return { exists: true, data: fallback };
  return { exists: true, data: JSON.parse(raw) };
}

function writeJsonWithBackup(filePath, data) {
  fs.mkdirSync(path.dirname(filePath), { recursive: true });
  if (fs.existsSync(filePath)) {
    const bakPath = `${filePath}.handoff-guard.bak`;
    if (!fs.existsSync(bakPath)) {
      fs.copyFileSync(filePath, bakPath);
    }
  }
  fs.writeFileSync(filePath, `${JSON.stringify(data, null, 2)}\n`, 'utf8');
}

function buildHookCommand(scriptPath) {
  return `node ${JSON.stringify(scriptPath.replace(/\\/g, '/'))}`;
}

function isGuardEntry(entry) {
  const hooksList = Array.isArray(entry?.hooks) ? entry.hooks : [entry];
  return hooksList.some((h) => typeof h?.command === 'string' && h.command.includes('handoff-guard.mjs'));
}

function upsertHookGroup(list, nextGroup) {
  const arr = Array.isArray(list) ? list : [];
  const filtered = arr.filter((item) => !isGuardEntry(item));
  filtered.push(nextGroup);
  return filtered;
}

function installHooks(homeDir, requestedTargets = null) {
  const srcHook = path.join(REPO_ROOT, 'hooks', 'handoff-guard.mjs');
  const destHook = path.join(homeDir, '.agents', 'hooks', 'handoff-guard.mjs');
  fs.mkdirSync(path.dirname(destHook), { recursive: true });
  fs.copyFileSync(srcHook, destHook);

  const cmd = buildHookCommand(destHook);
  const wantAgy = !requestedTargets || requestedTargets.has('antigravity');
  const wantClaude = !requestedTargets || requestedTargets.has('claude');

  const agyHooksPath = path.join(homeDir, '.gemini', 'config', 'hooks.json');
  if (wantAgy) {
    const agyParsed = readJsonSafe(agyHooksPath, {});
    const agyData = agyParsed.data && typeof agyParsed.data === 'object' ? agyParsed.data : {};
    agyData['handoff-guard'] = {
      PostToolUse: [
        {
          matcher: 'edit_file|write_file|replace_file_content|write_to_file|multi_replace_file_content',
          hooks: [{ type: 'command', command: cmd, timeout: 10 }],
        },
      ],
      Stop: [{ type: 'command', command: cmd, timeout: 10 }],
    };
    writeJsonWithBackup(agyHooksPath, agyData);
  }

  const claudeSettingsPath = path.join(homeDir, '.claude', 'settings.json');
  if (wantClaude) {
    const claudeParsed = readJsonSafe(claudeSettingsPath, {});
    const claudeData = claudeParsed.data && typeof claudeParsed.data === 'object' ? claudeParsed.data : {};
    if (!claudeData.hooks || typeof claudeData.hooks !== 'object') {
      claudeData.hooks = {};
    }
    claudeData.hooks.PostToolUse = upsertHookGroup(claudeData.hooks.PostToolUse, {
      matcher: 'Edit|Write|MultiEdit|NotebookEdit',
      hooks: [{ type: 'command', command: cmd, timeout: 10 }],
    });
    claudeData.hooks.Stop = upsertHookGroup(claudeData.hooks.Stop, {
      hooks: [{ type: 'command', command: cmd, timeout: 10 }],
    });
    writeJsonWithBackup(claudeSettingsPath, claudeData);
  }

  return {
    destHook,
    agyHooksPath: wantAgy ? agyHooksPath : null,
    claudeSettingsPath: wantClaude ? claudeSettingsPath : null,
  };
}

function uninstallHooks(homeDir) {
  const destHook = path.join(homeDir, '.agents', 'hooks', 'handoff-guard.mjs');
  removeExistingPath(destHook);

  const agyHooksPath = path.join(homeDir, '.gemini', 'config', 'hooks.json');
  if (fs.existsSync(agyHooksPath)) {
    const agyData = readJsonSafe(agyHooksPath, {}).data;
    if (agyData && typeof agyData === 'object' && 'handoff-guard' in agyData) {
      delete agyData['handoff-guard'];
      writeJsonWithBackup(agyHooksPath, agyData);
    }
  }

  const claudeSettingsPath = path.join(homeDir, '.claude', 'settings.json');
  if (fs.existsSync(claudeSettingsPath)) {
    const claudeData = readJsonSafe(claudeSettingsPath, {}).data;
    if (claudeData?.hooks && typeof claudeData.hooks === 'object') {
      for (const eventName of ['PostToolUse', 'Stop']) {
        if (Array.isArray(claudeData.hooks[eventName])) {
          claudeData.hooks[eventName] = claudeData.hooks[eventName].filter((item) => !isGuardEntry(item));
          if (claudeData.hooks[eventName].length === 0) {
            delete claudeData.hooks[eventName];
          }
        }
      }
      if (Object.keys(claudeData.hooks).length === 0) {
        delete claudeData.hooks;
      }
      writeJsonWithBackup(claudeSettingsPath, claudeData);
    }
  }
}

function cmdInstall(opts) {
  const homeDir = getHomeDir();
  const srcSkillDir = path.join(REPO_ROOT, 'skills', 'continue');
  const canonicalDir = path.join(homeDir, '.agents', 'skills', 'continue');

  fs.mkdirSync(path.dirname(canonicalDir), { recursive: true });
  removeExistingPath(canonicalDir);
  copyDirRecursive(srcSkillDir, canonicalDir);
  console.log(`[ok] Installed canonical skill -> ${canonicalDir}`);

  const allTargets = getDefaultSkillTargets(homeDir);
  const requested = opts.targets ? new Set(opts.targets.split(',').map((s) => s.trim().toLowerCase())) : null;

  for (const t of allTargets) {
    const shouldInstall = requested ? requested.has(t.name) : t.always || (t.probe && fs.existsSync(t.probe));
    if (!shouldInstall) continue;
    const mode = linkOrCopyDir(canonicalDir, t.path);
    console.log(`[ok] Linked ${t.name} (${mode}) -> ${t.path}`);
  }

  if (opts.withHooks) {
    const hooksInfo = installHooks(homeDir, requested);
    console.log(`[ok] Installed hook script -> ${hooksInfo.destHook}`);
    if (hooksInfo.agyHooksPath) {
      console.log(`[ok] Configured Antigravity hooks -> ${hooksInfo.agyHooksPath}`);
    }
    if (hooksInfo.claudeSettingsPath) {
      console.log(`[ok] Configured Claude Code hooks -> ${hooksInfo.claudeSettingsPath}`);
    }
  } else {
    console.log('[skip] Hook installation skipped (--no-hooks).');
  }
}

function cmdUninstall() {
  const homeDir = getHomeDir();
  const canonicalDir = path.join(homeDir, '.agents', 'skills', 'continue');
  for (const t of getDefaultSkillTargets(homeDir)) {
    if (fs.existsSync(t.path)) {
      removeExistingPath(t.path);
      console.log(`[removed] ${t.path}`);
    }
  }
  if (fs.existsSync(canonicalDir)) {
    removeExistingPath(canonicalDir);
    console.log(`[removed] ${canonicalDir}`);
  }
  uninstallHooks(homeDir);
  console.log('[ok] Uninstalled agent-continue skill & handoff-guard hooks.');
}

function linkVaultFile(vaultPath, rootPath) {
  removeExistingPath(rootPath);
  if (process.platform === 'win32') {
    fs.linkSync(vaultPath, rootPath);
    return 'hardlink';
  }
  const rel = path.relative(path.dirname(rootPath), vaultPath);
  fs.symlinkSync(rel, rootPath);
  return 'symlink';
}

function prependAgentsSection0(existingContent, lang) {
  const marker = lang === 'zh' ? '跨 Agent 交接' : 'Cross-Agent Handoff';
  if (existingContent.includes(marker) || existingContent.includes('HANDOFF.md')) {
    return { changed: false, content: existingContent };
  }
  const block =
    lang === 'zh'
      ? `## 0. 跨 Agent 交接与沟通铁律\n1. **开场必读**：每次新会话先读 \`CONTEXT.md\`、\`TASKS.md\`、\`HANDOFF.md\`（若无则查 \`docs/\`）。\n2. **阶段与收尾必更**：每完成一个独立功能/修复或结束本轮改动前，主动原地更新 \`HANDOFF.md\`（严格 ≤ 300 字，只写 5 项）与 \`TASKS.md\`。\n3. **沟通铁律**：全程使用中文沟通；不要重复询问 \`CONTEXT.md\` 已拍板定好的事。\n4. **防分叉编辑**：原地编辑上述三份文件，避免删旧重建断开与 \`docs/\` 的链接。\n\n`
      : `## 0. Cross-Agent Handoff Rules\n1. **Read First**: At session start, read \`CONTEXT.md\`, \`TASKS.md\`, and \`HANDOFF.md\` (check \`docs/\` if absent).\n2. **Update on Milestones & Exit**: After finishing a feature/fix or before ending a session, update \`HANDOFF.md\` (<= 120 words, 5 items) and \`TASKS.md\` in-place.\n3. **Communication**: Reply in the user's language. Never re-ask decisions locked in \`CONTEXT.md\`.\n4. **Preserve Links**: Edit memory files in-place to preserve links with \`docs/\`.\n\n`;

  const lines = existingContent.split(/\r?\n/);
  if (lines[0]?.startsWith('# ')) {
    return {
      changed: true,
      content: `${lines[0]}\n\n${block}${lines.slice(1).join('\n').replace(/^\n+/, '')}`,
    };
  }
  return { changed: true, content: `${block}${existingContent}` };
}

function cmdInit(opts) {
  const targetDir = path.resolve(opts.dir || '.');
  const lang = opts.lang === 'zh' ? 'zh' : 'en';
  const tplDir = path.join(REPO_ROOT, 'templates', lang);
  fs.mkdirSync(targetDir, { recursive: true });

  // 1. AGENTS.md (safe merge if exists)
  const agentsDest = path.join(targetDir, 'AGENTS.md');
  if (fs.existsSync(agentsDest) && !opts.force) {
    const existing = fs.readFileSync(agentsDest, 'utf8');
    const merged = prependAgentsSection0(existing, lang);
    if (merged.changed) {
      fs.writeFileSync(agentsDest, merged.content, 'utf8');
      console.log(`[updated] Prepended handoff rules -> ${agentsDest}`);
    } else {
      console.log(`[skip] Existing AGENTS.md already includes handoff rules -> ${agentsDest}`);
    }
  } else {
    fs.copyFileSync(path.join(tplDir, 'AGENTS.md'), agentsDest);
    console.log(`[created] ${agentsDest}`);
  }

  // 2. CLAUDE.md & HOW-TO-USE.md
  for (const fname of ['CLAUDE.md', 'HOW-TO-USE.md']) {
    const dest = path.join(targetDir, fname);
    if (!fs.existsSync(dest) || opts.force) {
      fs.copyFileSync(path.join(tplDir, fname), dest);
      console.log(`[created] ${dest}`);
    } else {
      console.log(`[skip] Already exists -> ${dest}`);
    }
  }

  // 3. CONTEXT.md, TASKS.md, HANDOFF.md (+ optional Obsidian docs/ sync)
  const memoryFiles = ['CONTEXT.md', 'TASKS.md', 'HANDOFF.md'];
  if (opts.obsidian) {
    const docsDir = path.join(targetDir, 'docs');
    fs.mkdirSync(docsDir, { recursive: true });

    const indexDest = path.join(docsDir, 'INDEX.md');
    if (!fs.existsSync(indexDest) || opts.force) {
      fs.copyFileSync(path.join(tplDir, 'INDEX.md'), indexDest);
      console.log(`[created] ${indexDest}`);
    }

    for (const fname of memoryFiles) {
      const vaultFile = path.join(docsDir, fname);
      const rootFile = path.join(targetDir, fname);
      const vaultExistedBefore = fs.existsSync(vaultFile);
      const rootExistedBefore = fs.existsSync(rootFile);

      if (!vaultExistedBefore || opts.force) {
        if (rootExistedBefore && !vaultExistedBefore) {
          fs.copyFileSync(rootFile, vaultFile);
        } else {
          fs.copyFileSync(path.join(tplDir, fname), vaultFile);
        }
        console.log(`[created] ${vaultFile}`);
      }

      if (!rootExistedBefore || opts.force || (rootExistedBefore && !vaultExistedBefore)) {
        const mode = linkVaultFile(vaultFile, rootFile);
        console.log(`[linked] ${rootFile} <-> ${vaultFile} (${mode})`);
      } else {
        const s1 = fs.statSync(rootFile);
        const s2 = fs.statSync(vaultFile);
        if (s1.dev === s2.dev && s1.ino === s2.ino) {
          console.log(`[ok] Already linked -> ${rootFile} <-> ${vaultFile}`);
        } else {
          console.log(`[skip] Both exist independently -> ${rootFile} & ${vaultFile}`);
        }
      }
    }
  } else {
    for (const fname of memoryFiles) {
      const dest = path.join(targetDir, fname);
      if (!fs.existsSync(dest) || opts.force) {
        fs.copyFileSync(path.join(tplDir, fname), dest);
        console.log(`[created] ${dest}`);
      } else {
        console.log(`[skip] Already exists -> ${dest}`);
      }
    }
  }
}

function cmdDoctor(opts) {
  const homeDir = getHomeDir();
  const projectDir = path.resolve(opts.dir || '.');
  let issues = 0;

  const canonicalSkill = path.join(homeDir, '.agents', 'skills', 'continue', 'SKILL.md');
  console.log(`Canonical skill: ${fs.existsSync(canonicalSkill) ? 'OK' : 'MISSING'} (${canonicalSkill})`);
  if (!fs.existsSync(canonicalSkill)) issues += 1;

  for (const t of getDefaultSkillTargets(homeDir)) {
    if (!t.always && (!t.probe || !fs.existsSync(t.probe))) continue;
    const ok = fs.existsSync(path.join(t.path, 'SKILL.md'));
    console.log(`Skill [${t.name}]: ${ok ? 'OK' : 'MISSING'} (${t.path})`);
    if (!ok) issues += 1;
  }

  const hookFile = path.join(homeDir, '.agents', 'hooks', 'handoff-guard.mjs');
  console.log(`Hook script: ${fs.existsSync(hookFile) ? 'OK' : 'MISSING'} (${hookFile})`);

  for (const cfg of [
    { label: 'Antigravity hooks.json', file: path.join(homeDir, '.gemini', 'config', 'hooks.json') },
    { label: 'Claude settings.json', file: path.join(homeDir, '.claude', 'settings.json') },
  ]) {
    if (!fs.existsSync(cfg.file)) {
      console.log(`${cfg.label}: NOT FOUND (${cfg.file})`);
      continue;
    }
    try {
      const parsed = JSON.parse(fs.readFileSync(cfg.file, 'utf8'));
      const raw = JSON.stringify(parsed);
      const wired = raw.includes('handoff-guard.mjs');
      console.log(`${cfg.label}: valid JSON, handoff-guard=${wired ? 'ENABLED' : 'off'}`);
    } catch (err) {
      console.log(`${cfg.label}: INVALID JSON (${err.message})`);
      issues += 1;
    }
  }

  for (const fname of ['CONTEXT.md', 'TASKS.md', 'HANDOFF.md']) {
    const rootFile = path.join(projectDir, fname);
    const docsFile = path.join(projectDir, 'docs', fname);
    if (fs.existsSync(rootFile) && fs.existsSync(docsFile)) {
      const s1 = fs.statSync(rootFile);
      const s2 = fs.statSync(docsFile);
      const synced = s1.dev === s2.dev && s1.ino === s2.ino;
      console.log(`Link [${fname} <-> docs/${fname}]: ${synced ? 'SYNCED' : 'DIVERGED (re-link recommended)'}`);
      if (!synced) issues += 1;
    }
  }

  process.exitCode = issues > 0 ? 1 : 0;
}

function printHelp() {
  console.log(`agent-continue v${PKG_VERSION}

Usage:
  agent-continue install [--with-hooks | --no-hooks] [--targets antigravity,claude,codex]
  agent-continue uninstall
  agent-continue init [dir] [--obsidian] [--lang en|zh] [--force]
  agent-continue doctor [dir]
  agent-continue --version | --help`);
}

function parseArgs(argv) {
  const args = [...argv];
  const first = args[0];
  const command = !first ? 'help' : first.startsWith('-') ? 'install' : args.shift();
  const opts = { withHooks: true, lang: 'en', obsidian: false, force: false };

  while (args.length > 0) {
    const a = args.shift();
    if (a === '--with-hooks') opts.withHooks = true;
    else if (a === '--no-hooks') opts.withHooks = false;
    else if (a === '--obsidian') opts.obsidian = true;
    else if (a === '--force') opts.force = true;
    else if (a === '--lang') opts.lang = args.shift() || 'en';
    else if (a.startsWith('--lang=')) opts.lang = a.split('=')[1];
    else if (a === '--targets') opts.targets = args.shift() || '';
    else if (a.startsWith('--targets=')) opts.targets = a.split('=')[1];
    else if (!a.startsWith('-') && !opts.dir) opts.dir = a;
  }
  return { command, opts };
}

function main() {
  const raw = process.argv.slice(2);
  if (raw.includes('--version') || raw.includes('-v')) {
    console.log(PKG_VERSION);
    return;
  }
  if (raw.length === 0 || raw.includes('--help') || raw.includes('-h')) {
    printHelp();
    return;
  }
  const { command, opts } = parseArgs(raw);
  if (command === 'install') cmdInstall(opts);
  else if (command === 'uninstall') cmdUninstall();
  else if (command === 'init') cmdInit(opts);
  else if (command === 'doctor') cmdDoctor(opts);
  else printHelp();
}

main();
