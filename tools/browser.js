// Finds a Chromium that works here: Playwright's own, else $CHROME, else the one Claude's cloud machines ship with.
const fs = require('fs'); const { chromium } = require('playwright');
exports.launch = () => {
  const opts = { args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] };
  const own = chromium.executablePath();
  for (const p of [process.env.CHROME, own, '/opt/pw-browsers/chromium']) if (p && fs.existsSync(p)) { if (p !== own) opts.executablePath = p; return chromium.launch(opts); }
  throw new Error('No Chromium found. Run: npx playwright install chromium');
};
