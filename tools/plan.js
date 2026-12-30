/* Fills in the parts of a plan that come from the voice, so a new take never means retyping times.
   "lines": "timing.json"  loads the spoken lines (path next to the plan).   "duration": "voice" (or "frames": "voice")  uses the length of the voice.
   Any time may be written as "L3" (line 3 starts, counting from 0), "L3.end", "L3+0.4" or "L3.end-0.2". Plans in frames get frames. */
const fs = require('fs'), path = require('path');
module.exports = (file) => { const p = JSON.parse(fs.readFileSync(file, 'utf8')), dir = path.dirname(file), tf = path.join(dir, typeof p.lines === 'string' ? p.lines : 'timing.json'), T = fs.existsSync(tf) ? JSON.parse(fs.readFileSync(tf, 'utf8')) : null;
  const fps = p.fps || 30, inFrames = 'frames' in p, unit = (s) => inFrames ? Math.round(s * fps) : +s.toFixed(3), need = (what) => { if (!T) throw new Error(`${what} needs ${tf}: run tools/voice_build.py first`); };
  if (typeof p.lines === 'string') { need('lines'); p.lines = T.lines; }
  for (const k of ['duration', 'frames']) if (p[k] === 'voice') { need(k); p[k] = k === 'frames' ? Math.round(T.dur * fps) : T.dur; }
  const walk = (o) => { for (const k in o) { const v = o[k]; if (v && typeof v === 'object') { if (o !== p || k !== 'lines') walk(v); } else if (typeof v === 'string' && k !== 'text') { const m = v.match(/^L(\d+)(\.end)?([+-]\d*\.?\d+)?$/); if (m) { need(v); const l = T.lines[+m[1]]; if (!l) throw new Error(`${v}: there are only ${T.lines.length} lines`); o[k] = unit((m[2] ? l.end : l.start) + +(m[3] || 0)); } } } };
  walk(p); return p; };
if (require.main === module) { const [, , a, b] = process.argv; fs.writeFileSync(b, JSON.stringify(module.exports(a))); }
