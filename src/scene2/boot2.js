// Scene two's lifecycle — procedural 3D WebGL Engineering Universe.
//
// Restores the live pointer-reactive WebGL room (universe.js, cards.js,
// ribbon.js, particles.js, shaders2.js) with Aman's 12 core AI & Systems
// modules, interactive hover/click domain HUD, and visibility-gated rendering.

import { createGL } from '../gl/renderer.js';
import { Universe } from './universe.js';
import { T2 } from './timeline2.js';

const DEFAULT_HUD = {
  domain: '8 Technical Domains',
  title: 'AI & Systems Stack',
  desc: 'Hover or click any module to inspect Aman Mishra’s production stack across LLM orchestration, retrieval, fine-tuning, backend, and cloud.',
};

export async function initUniverse() {
  const section = document.getElementById('universe');
  const canvas = document.getElementById('universeStage');
  const veil = document.getElementById('uniVeil');
  const hud = document.getElementById('uniHud');
  const hudDomain = document.getElementById('uniHudDomain');
  const hudTitle = document.getElementById('uniHudTitle');
  const hudDesc = document.getElementById('uniHudDesc');

  if (!section || !canvas) return null;

  const gl = createGL(canvas);
  if (!gl) {
    section.classList.add('is-fallback', 'is-on');
    if (veil) veil.style.opacity = '0';
    return null;
  }

  const uni = new Universe(canvas, gl);
  await uni.load();

  const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const coarseMQ = matchMedia('(pointer: coarse)');
  const state = { started: 0, running: false, visible: false, raf: 0, last: 0, entered: false };

  let lockedIndex = -1;
  let lastHudIndex = -2;

  function updateHud(idx) {
    if (!hud || idx === lastHudIndex) return;
    lastHudIndex = idx;
    const card = idx >= 0 ? uni.cards[idx] : null;
    const info = card?.meta || DEFAULT_HUD;
    if (hudDomain) hudDomain.textContent = info.domain;
    if (hudTitle) hudTitle.textContent = info.title;
    if (hudDesc) hudDesc.textContent = info.desc;
    hud.classList.toggle('is-active', idx >= 0);
  }

  let scrollRoom = Math.max(0, section.offsetHeight - window.innerHeight);

  function resize() {
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    uni.resize(window.innerWidth, window.innerHeight, dpr);
    scrollRoom = Math.max(0, section.offsetHeight - window.innerHeight);
  }
  resize();

  let resizeId;
  window.addEventListener('resize', () => {
    clearTimeout(resizeId);
    resizeId = setTimeout(resize, 140);
  });

  section.addEventListener('pointermove', (e) => {
    const r = canvas.getBoundingClientRect();
    const px = e.clientX - r.left;
    const py = e.clientY - r.top;
    uni.pointer.tx = (px / r.width) * 2 - 1;
    uni.pointer.ty = (py / r.height) * 2 - 1;
    uni.pointer.inside = true;

    if (!coarseMQ.matches) {
      const hit = uni.pick(px, py);
      uni.hovered = hit >= 0 ? hit : lockedIndex;
      canvas.style.cursor = hit >= 0 ? 'pointer' : '';
      updateHud(hit >= 0 ? hit : lockedIndex);
    }
  }, { passive: true });

  section.addEventListener('pointerleave', () => {
    uni.pointer.inside = false;
    uni.hovered = lockedIndex;
    canvas.style.cursor = '';
    updateHud(lockedIndex);
  });

  section.addEventListener('click', (e) => {
    if (e.target.closest('.universe__hud')) return;
    const r = canvas.getBoundingClientRect();
    const hit = uni.pick(e.clientX - r.left, e.clientY - r.top);
    lockedIndex = hit === lockedIndex ? -1 : hit;
    uni.hovered = lockedIndex;
    updateHud(lockedIndex);
  });

  const frame = (now) => {
    if (!state.running) return;
    const dt = Math.min(0.05, (now - state.last) / 1000 || 0.016);
    state.last = now;
    const t = reduced ? T2.alive + 2 : (now - state.started) / 1000;

    const r = section.getBoundingClientRect();
    const scroll = scrollRoom > 4 ? Math.min(1, Math.max(0, -r.top / scrollRoom)) : 0;

    const s = uni.render(t, dt, scroll);
    if (s?.interactive) section.classList.add('is-live');
    if (reduced) { state.running = false; return; }
    state.raf = requestAnimationFrame(frame);
  };

  const start = () => {
    if (state.running) return;
    state.running = true;
    state.last = performance.now();
    if (!state.started) state.started = performance.now();
    if (!state.entered) {
      state.entered = true;
      section.classList.add('is-on');
      if (veil) veil.style.opacity = '0';
    }
    state.raf = requestAnimationFrame(frame);
  };

  const stop = () => {
    state.running = false;
    cancelAnimationFrame(state.raf);
  };

  new IntersectionObserver((entries) => {
    for (const e of entries) {
      state.visible = e.isIntersecting;
      if (e.isIntersecting) start();
      else stop();
    }
  }, { threshold: 0.16 }).observe(section);

  document.addEventListener('visibilitychange', () => {
    if (document.visibilityState === 'hidden') stop();
    else if (state.visible) start();
  });

  window.__uni = uni;
  window.__shot2 = async (name = 'universe', at = null) => {
    const t = at !== null ? at : (performance.now() - state.started) / 1000;
    uni.render(t, 0.016, 0);
    const url = canvas.toDataURL('image/png');
    await fetch(`/__shot?name=${encodeURIComponent(name)}`, { method: 'POST', body: url });
    return `${canvas.width}x${canvas.height} @ t=${t.toFixed(2)}`;
  };

  return { uni, section };
}
