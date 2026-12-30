#!/usr/bin/env node
/* One renderer for every engine in engines/.
   node tools/render.js <engine> <plan.json> <out.mp4> [--audio mix.wav] [--workers 4] [--from s] [--to s]
   node tools/render.js <engine> <plan.json> <sheet.jpg> --stills 0.1,2,5      (contact sheet, look at it BEFORE a full render)
   A page exposes window.init(plan), window.render(frame), window.ready and draws on <canvas id="c">. */
const http = require('http'), fs = require('fs'), path = require('path'), os = require('os'); const { spawnSync } = require('child_process');
const ROOT = path.resolve(__dirname, '..'); const { launch } = require('./browser');
const a = process.argv.slice(2), opt = {}; const pos = [];
for (let i = 0; i < a.length; i++) a[i].startsWith('--') ? (opt[a[i].slice(2)] = a[++i]) : pos.push(a[i]);
const [engine, planFile, out] = pos; if (!out) { console.error(fs.readFileSync(__filename, 'utf8').split('*/')[0]); process.exit(1); }
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.woff2': 'font/woff2', '.png': 'image/png', '.jpg': 'image/jpeg' };
const server = http.createServer((q, r) => { if (q.url === '/favicon.ico') { r.writeHead(204); return r.end(); } const f = path.join(ROOT, path.normalize(decodeURIComponent(q.url.split('?')[0])));
  if (!f.startsWith(ROOT + path.sep) || !fs.existsSync(f) || !fs.statSync(f).isFile()) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'content-type': TYPES[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r); });
const ff = (args) => { const r = spawnSync('ffmpeg', ['-v', 'error', '-y', ...args], { stdio: 'inherit' }); if (r.status !== 0) { console.error('ffmpeg failed'); process.exit(1); } };
(async () => {
  const plan = JSON.parse(fs.readFileSync(planFile, 'utf8')), fps = plan.fps || 30, total = plan.frames || Math.round(plan.duration * fps);
  const stills = opt.stills && opt.stills.split(',').map((s) => Math.min(total - 1, Math.round(+s * fps)));
  const f0 = Math.round((opt.from || 0) * fps), f1 = Math.min(total, opt.to ? Math.round(opt.to * fps) : total);
  const frames = stills || Array.from({ length: f1 - f0 }, (_, i) => f0 + i), W = Math.min(+(opt.workers || Math.min(4, os.cpus().length)), frames.length);
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'frames-')); await new Promise((r) => server.listen(0, '127.0.0.1', r));
  const url = `http://127.0.0.1:${server.address().port}/engines/${engine}/index.html`; let done = 0, next = 0; const t0 = Date.now(), CH = 6;
  await Promise.all(Array.from({ length: W }, async () => {
    const b = await launch(), p = await b.newPage({ viewport: { width: plan.width || 1080, height: plan.height || 1920 } }); let bad = null;
    p.on('pageerror', (e) => { bad = e; console.error('PAGE ERROR', e.message); }); p.on('console', (m) => m.type() === 'error' && console.error('PAGE', m.text()));
    await p.goto(url); await p.waitForFunction('window.ready', null, { timeout: 120000 }); await p.evaluate((pl) => window.init(pl), plan); await p.evaluate(() => document.fonts.ready);
    while (next < frames.length) { const s = next; next += CH; for (let i = s; i < Math.min(frames.length, s + CH); i++) {
      const d = await p.evaluate((f) => { window.render(f); return document.getElementById('c').toDataURL('image/jpeg', 0.94); }, frames[i]); if (bad) throw bad;
      fs.writeFileSync(path.join(tmp, String(i).padStart(5, '0') + '.jpg'), Buffer.from(d.split(',')[1], 'base64'));
      if (++done % 60 === 0) console.log(`${done}/${frames.length} frames, ${((Date.now() - t0) / done / 1000).toFixed(2)} s each`); } }
    await b.close(); }));
  server.close(); fs.mkdirSync(path.dirname(path.resolve(out)), { recursive: true }); const seq = path.join(tmp, '%05d.jpg');
  if (stills) { const n = Math.min(6, frames.length); ff(['-framerate', '1', '-i', seq, '-vf', `scale=300:-2,tile=${n}x${Math.ceil(frames.length / n)}:padding=6`, '-frames:v', '1', out]); }
  else { const au = opt.audio ? ['-ss', String(f0 / fps), '-i', opt.audio] : [], enc = opt.audio ? ['-map', '0:v', '-map', '1:a', '-c:a', 'aac', '-b:a', '192k', '-shortest'] : [];
    ff(['-framerate', String(fps), '-i', seq, ...au, ...enc, '-vf', 'scale=1080:1920:flags=lanczos', '-c:v', 'libx264', '-preset', 'slow', '-crf', '18', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out]); }
  fs.rmSync(tmp, { recursive: true, force: true }); console.log('wrote', out, `in ${((Date.now() - t0) / 1000).toFixed(0)} s`);
})().catch((e) => { console.error(e); process.exit(1); });
