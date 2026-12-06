---
name: gsap
description: Animações com GSAP (GreenSock) — tweens, timelines, stagger, easing, SplitText, texto animado, intros de site. Use quando pedirem GSAP ou uma sequência de animações em JavaScript.
---

# GSAP

GSAP é 100% grátis (inclusive plugins como SplitText, ScrollTrigger, MorphSVG) desde 2025.

## Instalar
CDN (padrão):
```html
<script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/gsap.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/SplitText.min.js"></script>
```
npm: `npm i gsap` → `import { gsap } from "gsap"; import { SplitText } from "gsap/SplitText"; gsap.registerPlugin(SplitText);`

## O básico
```js
gsap.to(".caixa", { x: 200, rotation: 360, duration: 1, ease: "power2.out" }); // vai até
gsap.from(".titulo", { y: 50, opacity: 0, duration: 0.8 });                // vem de
gsap.fromTo(".a", { scale: 0 }, { scale: 1 });
gsap.set(".b", { opacity: 0 });                                            // instantâneo
```
Use `x/y/scale/rotation/opacity` (não `left/top`). `autoAlpha` = opacity + visibility.

## Timeline (sequência)
```js
const tl = gsap.timeline({ defaults: { duration: 0.6, ease: "power3.out" } });
tl.from(".logo", { y: -40, opacity: 0 })
  .from(".menu li", { y: -20, opacity: 0, stagger: 0.08 }, "-=0.3") // começa 0.3s antes
  .from(".hero h1", { y: 60, opacity: 0 }, "<");                    // junto com o anterior
// controle: tl.play() tl.pause() tl.reverse() tl.timeScale(2)
```

## Stagger, ease, repetição
- `stagger: 0.1` ou `{ each: 0.1, from: "center" }`
- Eases: `power1-4.in/out/inOut`, `back.out(1.7)`, `elastic.out(1,0.3)`, `bounce.out`, `expo.out`, `"none"`
- `repeat: -1, yoyo: true` = vai e volta para sempre

## Texto letra por letra
```js
const split = SplitText.create(".titulo", { type: "chars, words" });
gsap.from(split.chars, { y: 40, opacity: 0, stagger: 0.03, ease: "back.out(2)" });
```

## Interação
```js
const hover = gsap.to(".btn", { scale: 1.1, paused: true, duration: 0.2 });
btn.addEventListener("mouseenter", () => hover.play());
btn.addEventListener("mouseleave", () => hover.reverse());
// seguir o mouse liso:
const xTo = gsap.quickTo(".bola", "x", { duration: 0.4 }), yTo = gsap.quickTo(".bola", "y", { duration: 0.4 });
addEventListener("mousemove", e => { xTo(e.clientX); yTo(e.clientY); });
```

## Acessibilidade / React
```js
gsap.matchMedia().add("(prefers-reduced-motion: no-preference)", () => { /* animações aqui */ });
```
React: `npm i @gsap/react` → `useGSAP(() => { gsap.from(".x", {...}) }, { scope: ref })` (limpa sozinho).

## Erros comuns
- Elemento pisca antes de animar → esconda no CSS (`visibility:hidden`) e use `autoAlpha`.
- Rodar antes do DOM existir → script no fim do `<body>` ou `defer`.
- Para scroll, use a skill `scroll-animacao`.
