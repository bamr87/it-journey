import assert from 'node:assert/strict';
import { readFileSync, readdirSync } from 'node:fs';
import path from 'node:path';
import { test } from 'node:test';
import { fileURLToPath } from 'node:url';

// The trial has no theme stylesheet underneath it: every --zer0-* token its
// styles read has to come from the generated file tokens.css imports. That file
// is built with "emit": "changes" (../zer0.design.json), which leaves out any
// token whose value equals the design system's base, so a palette edit can drop
// one without a build error and leave an --ij-* name empty.
const here = path.dirname(fileURLToPath(import.meta.url));
const styles = path.join(here, '../src/styles');
const generated = path.join(here, '../../assets/css/site-tokens.css');

test('every --zer0-* token the styles read is declared by site-tokens.css', () => {
  const declared = new Set(
    [...readFileSync(generated, 'utf8').matchAll(/^\s*(--zer0-[\w-]+)\s*:/gm)].map((m) => m[1]),
  );
  const read = new Set<string>();
  for (const file of readdirSync(styles).filter((name) => name.endsWith('.css'))) {
    for (const m of readFileSync(path.join(styles, file), 'utf8').matchAll(/var\(\s*(--zer0-[\w-]+)/g)) {
      read.add(m[1]);
    }
  }
  assert.ok(read.size > 0, 'the styles read no --zer0-* token: is tokens.css still mapped onto the skin?');
  assert.deepEqual([...read].filter((name) => !declared.has(name)), []);
});
