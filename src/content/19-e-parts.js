/* Beta 1.2: the PC & server parts builder (w-parts.js) as a hands-on activity in "Memory, CPUs & motherboards up close" (hw10),
   which also makes it appear in the Arcade next to the PC Builder. */
(function () {
  const sec = COURSE.sections.find(s => s.id === 'hardware'); const m = sec && sec.modules.find(x => x.id === 'hw10'); if (!m) return;
  m.act = m.act ? (Array.isArray(m.act) ? m.act : [m.act]) : [];
  m.act.push({ type: 'parts', icon: '🧰', title: ['Parts builder: compatibility check', 'Montador de peças: compatibilidade', 'Armador de piezas: compatibilidad'] });
})();
