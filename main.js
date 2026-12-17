// Bonduma Hair Studio: WhatsApp links, header line, counters, the Visit fly-in.
document.documentElement.classList.add('js');

const WA = 'https://wa.me/237650304701?text=';
document.querySelectorAll('[data-wa]').forEach((a) => {
  const style = a.dataset.style;
  const msg = style
    ? `Hello Bonduma Hair Studio, I'd like to book style ${style}. Day and time: `
    : "Hello Bonduma Hair Studio, I'd like to book: ";
  a.href = WA + encodeURIComponent(msg);
  a.target = '_blank';
  a.rel = 'noopener';
});

const top = document.querySelector('.top');
const onScroll = () => top.classList.toggle('is-scrolled', window.scrollY > 8);
addEventListener('scroll', onScroll, { passive: true });
onScroll();

const still = matchMedia('(prefers-reduced-motion: reduce)').matches;

// Counters tick up once, the first time they are seen.
const tick = (el) => {
  const to = +el.dataset.to;
  if (still) { el.textContent = to; return; }
  const t0 = performance.now(), dur = 1200;
  const step = (t) => {
    const p = Math.min(1, (t - t0) / dur);
    el.textContent = Math.round(to * (1 - Math.pow(1 - p, 3)));
    if (p < 1) requestAnimationFrame(step);
  };
  el.textContent = 0;
  requestAnimationFrame(step);
};

const io = new IntersectionObserver((entries) => {
  entries.forEach((e) => {
    if (!e.isIntersecting) return;
    if (e.target.classList.contains('count')) tick(e.target);
    else e.target.classList.add('is-in');
    io.unobserve(e.target);
  });
}, { threshold: 0.35 });
document.querySelectorAll('.count, .visit').forEach((el) => io.observe(el));
