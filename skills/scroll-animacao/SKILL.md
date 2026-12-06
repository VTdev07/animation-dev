---
name: scroll-animacao
description: Animações ligadas à rolagem — GSAP ScrollTrigger (pin, scrub, parallax, reveal, scroll horizontal) e rolagem suave com Lenis. Use quando pedirem algo que acontece ao rolar a página.
---

# Animação no scroll (ScrollTrigger + Lenis)

## Instalar (CDN)
```html
<script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/gsap.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/ScrollTrigger.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/lenis@1/dist/lenis.min.js"></script>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/lenis@1/dist/lenis.css">
```
npm: `npm i gsap lenis`.

## Lenis + ScrollTrigger juntos (sempre assim)
```js
gsap.registerPlugin(ScrollTrigger);
const lenis = new Lenis();
lenis.on("scroll", ScrollTrigger.update);
gsap.ticker.add(t => lenis.raf(t * 1000));
gsap.ticker.lagSmoothing(0);
```

## Receitas
Aparecer ao entrar na tela:
```js
gsap.utils.toArray(".reveal").forEach(el =>
  gsap.from(el, { y: 60, opacity: 0, duration: 1,
    scrollTrigger: { trigger: el, start: "top 85%", toggleActions: "play none none reverse" } }));
```
Ligado ao dedo (scrub) + parallax:
```js
gsap.to(".fundo", { yPercent: 30, ease: "none",
  scrollTrigger: { trigger: ".hero", start: "top top", end: "bottom top", scrub: true } });
```
Seção fixa com timeline (pin):
```js
const tl = gsap.timeline({ scrollTrigger: { trigger: ".historia", start: "top top", end: "+=2000", pin: true, scrub: 1 } });
tl.from(".passo1", { opacity: 0 }).from(".passo2", { x: 300, opacity: 0 }).to(".passo1", { opacity: 0 });
```
Scroll horizontal:
```js
const trilho = document.querySelector(".trilho");
gsap.to(trilho, { x: () => -(trilho.scrollWidth - innerWidth), ease: "none",
  scrollTrigger: { trigger: ".horizontal", pin: true, scrub: 1, end: () => "+=" + trilho.scrollWidth, invalidateOnRefresh: true } });
```

## Dicas
- `markers: true` mostra as linhas de início/fim enquanto desenvolve (tire no final).
- `start: "top 80%"` = quando o topo do elemento chega a 80% da tela.
- Imagens carregando mudam a altura → `ScrollTrigger.refresh()` após `load`.
- Respeite `prefers-reduced-motion` (desligue Lenis e scrub).
