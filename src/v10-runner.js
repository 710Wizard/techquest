/* TechQuest code runner: runs learner code in a Web Worker so a mistake (like an endless loop) can't freeze the page.
   JavaScript runs offline. Python uses Pyodide (CPython compiled to WebAssembly), downloaded once from the jsDelivr CDN
   the first time Python is used, then cached by the browser. Shared by the app's Code Lab and the standalone /lab/ page. */
(function () {
  const PYODIDE = 'https://cdn.jsdelivr.net/pyodide/v0.26.4/full/';
  const WORKER_SRC = `
let py = null;
const fmt = v => { if (typeof v === 'string') return v; try { return JSON.stringify(v); } catch (e) { return String(v); } };
self.onmessage = async e => {
  const { id, lang, code, tests } = e.data; const out = [];
  try {
    if (lang === 'js') {
      const con = { log: (...a) => out.push(a.map(fmt).join(' ')), info: (...a) => out.push(a.map(fmt).join(' ')), warn: (...a) => out.push('⚠ ' + a.map(fmt).join(' ')), error: (...a) => out.push('✖ ' + a.map(fmt).join(' ')) };
      const AsyncFn = Object.getPrototypeOf(async function () {}).constructor;
      await new AsyncFn('console', '"use strict";\\n' + code + '\\n;\\n' + (tests || ''))(con);
    } else {
      if (!py) { self.postMessage({ id, status: 'loading' }); importScripts('${PYODIDE}pyodide.js'); py = await loadPyodide({ indexURL: '${PYODIDE}' }); self.postMessage({ id, status: 'ready' }); }
      py.setStdout({ batched: s => out.push(s) }); py.setStderr({ batched: s => out.push(s) });
      const ns = py.globals.get('dict')();
      await py.runPythonAsync(code + '\\n' + (tests || ''), { globals: ns }); ns.destroy && ns.destroy();
    }
    self.postMessage({ id, ok: true, out: out.join('\\n') });
  } catch (err) {
    let msg = String((err && err.message) || err);
    if (lang !== 'js') { const lines = msg.trim().split('\\n').filter(l => !/^\\s*[\\^~]+\\s*$/.test(l)); msg = lines.slice(-2).join('\\n'); }
    self.postMessage({ id, ok: false, out: out.join('\\n'), err: msg });
  }
};`;
  let worker = null, seq = 0; const pending = {};
  function make() {
    worker = new Worker(URL.createObjectURL(new Blob([WORKER_SRC], { type: 'text/javascript' })));
    worker.onmessage = e => { const p = pending[e.data.id]; if (!p) return; if (e.data.status) { p.onStatus && p.onStatus(e.data.status); if (e.data.status === 'loading') p.loading = true; else p.loading = false; return; } clearTimeout(p.timer); delete pending[e.data.id]; p.resolve(e.data); };
    worker.onerror = e => { Object.keys(pending).forEach(k => { const p = pending[k]; clearTimeout(p.timer); p.resolve({ ok: false, out: '', err: e.message || 'Worker error' }); delete pending[k]; }); };
  }
  function run(lang, code, tests, onStatus, limitMs) {
    if (!worker) make();
    const id = ++seq;
    return new Promise(resolve => {
      const p = pending[id] = { resolve, onStatus, loading: false };
      const arm = () => { p.timer = setTimeout(() => { if (p.loading) { arm(); return; } worker.terminate(); worker = null; delete pending[id]; resolve({ ok: false, out: '', err: 'TIMEOUT' }); }, limitMs || 8000); };
      arm();
      worker.postMessage({ id, lang, code, tests });
    });
  }
  function reset() { if (worker) worker.terminate(); worker = null; }
  window.TQRUN = { run, reset, PYODIDE };
})();
