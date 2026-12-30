#!/usr/bin/env node
/* One command from plan to judged video, with little output.
   npm run short -- <engine> <plan.json> <out.mp4> [cues.json]
   Makes the sound cues by itself (the engine's cues.py, or tools/cues.py) unless you give a cues file, and uses voice.wav from the plan's folder. Writes the mix, the video and out/judge/ (sheet.jpg, opening.jpg). */
const { spawnSync } = require('child_process'), fs = require('fs'), path = require('path'); const root = path.resolve(__dirname, '..');
const [engine, plan, out, given] = process.argv.slice(2); if (!out) { console.error('npm run short -- <engine> <plan.json> <out.mp4> [cues.json]'); process.exit(1); }
const base = out.replace(/\.mp4$/, ''), t0 = Date.now(); fs.mkdirSync(path.dirname(path.resolve(out)), { recursive: true });
const run = (name, cmd, args, soft) => { const r = spawnSync(cmd, args, { encoding: 'utf8' }), text = (r.stdout || '') + (r.stderr || ''); if ((r.status !== 0 && !soft) || /PAGE ERROR/.test(text)) { console.error(`FAILED at ${name}\n` + text.slice(-1200)); process.exit(1); } return text; };
const flat = base + '.plan.json', voice = path.join(path.dirname(plan), 'voice.wav'), own = path.join(root, 'engines', engine, 'cues.py'); run('plan', 'node', [path.join(root, 'tools/plan.js'), plan, flat]);
let cues = given; if (!cues) { cues = base + '.cues.json'; run('cues', 'python3', [fs.existsSync(own) ? own : path.join(root, 'tools/cues.py'), flat, cues, ...(fs.existsSync(voice) ? [voice] : [])]); }
const args = [path.join(root, 'tools/render.js'), engine, plan, out];
run('mix', 'python3', [path.join(root, 'tools/mix.py'), cues, base + '.wav']); args.push('--audio', base + '.wav');
run('render', 'node', args); console.log(run('judge', 'python3', [path.join(root, 'tools/judge.py'), out, 'out/judge'], true).trim()); console.log(`${out} done in ${((Date.now() - t0) / 1000).toFixed(0)} s`);
