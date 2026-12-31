/* Wspólne dla światła, klapy i nici: jedna pętla klatek, jeden nasłuch przewijania i jedno pilnowanie, co widać.
   Pętla i nasłuch istnieją tylko wtedy, gdy na ekranie jest coś, co z nich korzysta. */
window.Ruch = (() => {
  const kr = (a, b, t) => Math.max(0, Math.min(1, (t - a) / (b - a))), gl = (a, b, t) => { t = kr(a, b, t); return t * t * (3 - 2 * t); };
  const zywe = new Set(), sluchacze = new Set(); let nr = 0;
  const petla = t => { nr = 0; for (const f of [...zywe]) if (zywe.has(f) && !f(t)) zywe.delete(f); if (zywe.size) nr ||= requestAnimationFrame(petla); };
  const przewinieto = () => { for (const f of sluchacze) f(); };
  return {
    kr, gl, hyp: Math.hypot, spokojnie: matchMedia('(prefers-reduced-motion: reduce)'),
    obraz: src => { const i = new Image(); i.src = src; return i.decode().then(() => i); },
    /* f(czas) zwraca true, dopóki chce następnej klatki */
    klatka(f) { zywe.add(f); nr ||= requestAnimationFrame(petla); },
    stoj(f) { zywe.delete(f); if (!zywe.size && nr) { cancelAnimationFrame(nr); nr = 0; } },
    trwa: f => zywe.has(f),
    /* zmiana(widać) przy każdym wejściu i zejściu z ekranu; przewijanie() tylko pomiędzy nimi */
    naEkranie(el, { zapas = '0px', zmiana, przewijanie }) {
      let bylo;
      const o = new IntersectionObserver(l => {
        const jest = l.at(-1).isIntersecting; if (jest === bylo) return; bylo = jest;
        if (przewijanie) {
          const ile = sluchacze.size; if (jest) sluchacze.add(przewijanie); else sluchacze.delete(przewijanie);
          if (!ile && sluchacze.size) addEventListener('scroll', przewinieto, { passive: true }); else if (ile && !sluchacze.size) removeEventListener('scroll', przewinieto);
        }
        zmiana(jest);
      }, { rootMargin: `${zapas} 0px` });
      o.observe(el); return () => { o.disconnect(); if (przewijanie) sluchacze.delete(przewijanie); if (!sluchacze.size) removeEventListener('scroll', przewinieto); };
    }
  };
})();
