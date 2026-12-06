/* Helpers for TechQuest TV scenes (used by content/12-videos-*.js). Canvas is 640 x 360. */
window.VIDEOS = window.VIDEOS || {};
window.V = {
  e: (emo, x, y, o) => Object.assign({ k: 'e', emo, x, y }, o || {}),            // emoji/icon     o: s size, a anim, d delay, l label [en,pt,es], ls label size
  t: (txt, x, y, o) => Object.assign({ k: 't', txt, x, y }, o || {}),            // text           o: s size, c color, b bold, mono
  b: (x, y, w, h, c, o) => Object.assign({ k: 'b', x, y, w, h, c }, o || {}),    // box            o: l label, tc text color, ls, stroke
  a: (x1, y1, x2, y2, o) => Object.assign({ k: 'a', x1, y1, x2, y2 }, o || {}),  // arrow (draws)  o: c color, d delay
  m: (emo, x1, y1, x2, y2, o) => Object.assign({ k: 'm', emo, x1, y1, x2, y2 }, o || {}), // moving icon, loops. o: dur, s, d
  r: (x, y, w, h, c, o) => Object.assign({ k: 'r', x, y, w, h, c }, o || {}),    // bar that grows upward. o: l label
  c: (x, y, r, c, o) => Object.assign({ k: 'c', x, y, r, c }, o || {}),          // circle         o: l label, stroke
  p: (pd, o) => Object.assign({ k: 'p', pd }, o || {}),                            // path that draws itself
};
