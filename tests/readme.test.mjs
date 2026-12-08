import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const REPO_ROOT = path.resolve(__dirname, '..');

const EXPECTED_READMES = [
  'README.md',
  'README.zh-CN.md',
  'README.zh-TW.md',
  'README.ja.md',
  'README.ko.md',
  'README.es.md',
  'README.fr.md',
  'README.de.md',
  'README.pt.md',
  'README.ru.md',
  'README.ar.md',
  'README.hi.md',
  'README.id.md',
  'README.vi.md',
];

const EXPECTED_ASSETS = [
  './assets/hero-relay.jpg',
  './assets/before-after.jpg',
  './assets/obsidian-vault.jpg',
  './assets/hook-guard.jpg',
  './assets/promo-preview.gif',
];

const EXPECTED_VIDEO_LINKS = [
  'https://github.com/waitaoxiao985/agent-continue/releases/download/v1.0.0/promo.mp4',
  'https://github.com/waitaoxiao985/agent-continue/releases/download/v1.0.0/promo_zh.mp4',
];

test('all 14 language READMEs exist, cross-link cleanly, embed all 4 illustrations, and keep exact install URLs', () => {
  for (const imgRel of EXPECTED_ASSETS) {
    assert.ok(fs.existsSync(path.join(REPO_ROOT, imgRel)), `Missing asset: ${imgRel}`);
  }

  for (const readme of EXPECTED_READMES) {
    const filePath = path.join(REPO_ROOT, readme);
    assert.ok(fs.existsSync(filePath), `Missing README: ${readme}`);
    const content = fs.readFileSync(filePath, 'utf8');

    for (const target of EXPECTED_READMES) {
      assert.ok(content.includes(`./${target}`), `${readme} missing link to ./${target}`);
    }

    for (const imgRel of EXPECTED_ASSETS) {
      assert.ok(content.includes(imgRel), `${readme} missing illustration ${imgRel}`);
    }

    for (const vidUrl of EXPECTED_VIDEO_LINKS) {
      assert.ok(content.includes(vidUrl), `${readme} missing video URL ${vidUrl}`);
    }

    assert.ok(
      content.includes('https://raw.githubusercontent.com/waitaoxiao985/agent-continue/main/install.ps1'),
      `${readme} missing install.ps1 URL`
    );
    assert.ok(
      content.includes('https://raw.githubusercontent.com/waitaoxiao985/agent-continue/main/install.sh'),
      `${readme} missing install.sh URL`
    );
    assert.ok(
      content.includes('npx skills add waitaoxiao985/agent-continue'),
      `${readme} missing npx skills add command`
    );
    assert.equal(/小外套|gho_|magpie|139791/.test(content), false, `${readme} leaked private string`);
  }
});
