/* Runs the browser tests side by side: they mostly wait for the page, so this takes a fraction of the time and no check is skipped.
   Usage: node tests/run-all.js [how many at once, default 5]   (run python3 build.py first) */
const { spawn } = require('child_process'); const path = require('path');
const JOBS = ['e2e.js en', 'e2e.js pt', 'e2e.js es', 'features.js', 'player.js', 'pages.js', 'game.js'];
const n = +process.argv[2] || 5; const t0 = Date.now(); const bad = []; const queue = JOBS.slice();
const run = job => new Promise(res => {
  const [f, ...a] = job.split(' '); const t = Date.now(); let out = '';
  const c = spawn(process.execPath, [path.join(__dirname, f), ...a]); c.stdout.on('data', d => out += d); c.stderr.on('data', d => out += d);
  c.on('close', code => { if (code !== 0) bad.push(job); console.log(`\n===== ${code === 0 ? 'PASS' : 'FAIL'}  ${job}  (${Math.round((Date.now() - t) / 1000)}s)\n${out.trim()}`); res(); });
});
const worker = async () => { while (queue.length) await run(queue.shift()); };
Promise.all(Array.from({ length: n }, worker)).then(() => {
  console.log(`\n${JOBS.length - bad.length}/${JOBS.length} test files passed in ${Math.round((Date.now() - t0) / 1000)}s${bad.length ? '. FAILED: ' + bad.join(', ') : ''}`);
  process.exitCode = bad.length ? 1 : 0;
});
