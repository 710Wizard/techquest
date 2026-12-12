// Export the app's original trilingual exam question bank (src/v9-bank*.js) to JSON for the book's practice exams.
// Usage: node tools/export_bank.js > build/bank.json
global.window = { TQ_L: s => s, V9DATA: { BANK: [] } };
const fs = require('fs'), path = require('path');
const src = path.join(__dirname, '..', '..', 'src');
const files = fs.readdirSync(src).filter(f => /^v9-bank\d+\.js$/.test(f)).sort((a, b) => parseInt(a.slice(7)) - parseInt(b.slice(7)));
for (const f of files) eval(fs.readFileSync(path.join(src, f), 'utf8'));
const seen = new Set(), out = [];
for (const q of window.V9DATA.BANK) if (q && q.q && !seen.has(q.q)) { seen.add(q.q); out.push({ dom: q.dom, q: q.q, o: q.o, why: q.why }); }
process.stdout.write(JSON.stringify(out));
