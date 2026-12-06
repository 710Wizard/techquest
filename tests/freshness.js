/* Content freshness check (no browser needed). Usage: node tests/freshness.js
   1. Flags facts in the registry (src/v9-data.js) whose "date checked" is older than their recheck interval.
   2. Checks every course link in the content is a well-formed https address and lists the hosts,
      so a person can open them once a month. (It does not go online.) */
const fs = require('fs'), path = require('path');
global.window = global; global.document = {};
const src = path.join(__dirname, '..', 'src');
window.COURSE = { sections: [] };
const load = f => { try { eval(fs.readFileSync(f, 'utf8')); } catch (e) { console.log('load error', path.basename(f), e.message); process.exitCode = 1; } };
load(path.join(src, 'ui.js'));
fs.readdirSync(path.join(src, 'content')).sort().forEach(f => load(path.join(src, 'content', f)));
load(path.join(src, 'v9-data.js'));
const now = new Date(); const ym = now.getFullYear() * 12 + now.getMonth();
let due = 0;
console.log('== Fact registry');
V9DATA.FACTS.forEach(f => { const [y, m] = f.checked.split('-').map(Number); const age = ym - (y * 12 + m - 1); const late = age >= f.every; if (late) due++; console.log(`${late ? '⚠️  RECHECK' : '✓ ok     '} ${f.id.padEnd(12)} checked ${f.checked}, every ${f.every} mo · ${f.src} · ${f.url}`); });
console.log('\n== Links');
const text = JSON.stringify(COURSE) + JSON.stringify(V9DATA) + JSON.stringify(window.SOURCES || {});
// only real, clickable links: href attributes, plus the urls stored in the data files (lesson text also holds fake example addresses)
const links = [...new Set([...(JSON.stringify(COURSE).match(/href=\\"(https?:[^\\"]+)/g) || []).map(x => x.replace(/^href=\\"/, '')), ...V9DATA.FACTS.map(f => f.url), ...V9DATA.PROGRAMS.map(f => f.url), ...Object.values(window.SOURCES || {}).map(v => v[1])])]; const bad = links.filter(u => !u.includes('…')).filter(u => !/^https:\/\/[a-z0-9.-]+\.[a-z]{2,}(\/[^\s]*)?$/i.test(u));
const hosts = {}; links.filter(u => !u.includes('…')).forEach(u => { try { const h = new URL(u).host; hosts[h] = (hosts[h] || 0) + 1; } catch (e) { bad.push(u); } });
Object.keys(hosts).sort().forEach(h => console.log(`  ${String(hosts[h]).padStart(3)} × ${h}`));
console.log(`\n${links.length} unique links on ${Object.keys(hosts).length} sites · ${bad.length} badly formed · ${due} facts due for recheck`);
bad.forEach(u => console.log('  BAD: ' + u));
let noNext = 0; COURSE.sections.forEach(s => s.modules.forEach(m => { if (!m.lesson.some(c => c.nx)) { noNext++; console.log('  no Next-step card: ' + m.id); } }));
process.exit(bad.length || noNext ? 1 : 0);
