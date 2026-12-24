/* Volume 7 (Dec 22, 2026): Architecture, Delivery and Project Leadership. Exam maps for the book and the exam simulator.
   CompTIA Project+ PK0-005 (V5, launched Nov 8, 2022): max 90 questions, 90 min, pass 710 on 100-900.
   Domains: Project management concepts 33% · Project life cycle phases 30% · Tools and documentation 19% · Basics of IT and governance 18%.
   Scrum.org PSM I: 80 questions, 60 min, pass 85%, based on the 2020 Scrum Guide. Scrum.org doesn't publish weights: TechQuest groups the questions in three areas.
   Architecture foundations: TechQuest practice only (not an exam). All questions are original. */
(function () {
  Object.assign(window.CERTMAP, {
    pjp: { code: 'PK0-005', name: 'CompTIA Project+', exam: true, scale: [100, 900], pass: 710, d: [
      [["Project management concepts", "Conceitos de gestão de projetos", "Conceptos de gestión de proyectos"], 33],
      [["Project life cycle phases", "Fases do ciclo de vida do projeto", "Fases del ciclo de vida del proyecto"], 30],
      [["Tools and documentation", "Ferramentas e documentação", "Herramientas y documentación"], 19],
      [["Basics of IT and governance", "Fundamentos de TI e governança", "Fundamentos de TI y gobierno"], 18]] },
    psm: { code: 'PSM I', name: 'Scrum.org Professional Scrum Master I', exam: true, scale: [0, 100], pass: 85, passNote: [`85% = 68 of 80. Scrum.org doesn't publish topic weights: TechQuest groups the questions in three areas`, `85% = 68 de 80. A Scrum.org não publica pesos por tema: o TechQuest agrupa as questões em três áreas`, `85% = 68 de 80. Scrum.org no publica pesos por tema: TechQuest agrupa las preguntas en tres áreas`], d: [
      [["Scrum theory, pillars and values", "Teoria, pilares e valores do Scrum", "Teoría, pilares y valores de Scrum"], 30],
      [["Accountabilities, events, artifacts and commitments", "Responsabilidades, eventos, artefatos e compromissos", "Responsabilidades, eventos, artefactos y compromisos"], 50],
      [["Applying Scrum: product value, teams and scaling", "Aplicando o Scrum: valor do produto, times e escala", "Aplicar Scrum: valor del producto, equipos y escalado"], 20]] },
    arc: { code: 'ARCH', name: 'Architecture foundations (TechQuest practice)', exam: false, scale: [0, 100], pass: 70, d: [
      [["Architecture fundamentals and enterprise architecture", "Fundamentos de arquitetura e arquitetura corporativa", "Fundamentos de arquitectura y arquitectura empresarial"], 40],
      [["Solution and cloud architecture", "Arquitetura de soluções e de nuvem", "Arquitectura de soluciones y de nube"], 35],
      [["Security, data and integration architecture", "Arquitetura de segurança, dados e integração", "Arquitectura de seguridad, datos e integración"], 25]] },
  });
  Object.assign(window.SOURCES || (window.SOURCES = {}), {
    pk005: ['CompTIA Project+ (PK0-005)', 'https://www.comptia.org/en-us/certifications/project/'],
    psm1: ['Scrum.org: Professional Scrum Master I', 'https://www.scrum.org/assessments/professional-scrum-master-i-certification'],
  });
  const EX = { pm1: ['pjp:1', 'pjp:2', 'pjp:3'], pm2: ['psm:1', 'psm:2', 'psm:3'], itim1: ['pjp:4'] };
  window.TQ_RW = window.TQ_RW || {}; Object.keys(EX).forEach(id => { const r = window.TQ_RW[id] || (window.TQ_RW[id] = {}); r.ex = (r.ex || []).concat(EX[id]); });
})();
