#!/usr/bin/env node
/* npm run check: draws a few frames of every engine's example and mixes one soundtrack. Look at out/check/*.jpg afterwards. */
const { spawnSync } = require('child_process'), fs = require('fs'), path = require('path'); process.chdir(path.resolve(__dirname, '..')); let bad = 0;
const run = (name, cmd, args) => { const r = spawnSync(cmd, args, { encoding: 'utf8' }), text = (r.stdout || '') + (r.stderr || ''), ok = r.status === 0 && !/PAGE ERROR/.test(text); if (!ok) bad++; console.log(ok ? 'ok  ' : 'FAIL', name, ok ? '' : text.slice(-600)); };
for (const e of fs.readdirSync('engines')) run(e, 'node', ['tools/render.js', e, `engines/${e}/example.json`, `out/check/${e}.jpg`, '--stills', '0,2,4,6']);
run('sound cues', 'python3', ['engines/neon-race/cues.py', 'engines/neon-race/example.json', 'out/check/cues.json']); run('sound mix', 'python3', ['tools/mix.py', 'out/check/cues.json', 'out/check/mix.wav']);
process.exit(bad ? 1 : 0);
