---
name: css-animacao
description: Animações só com CSS — transition, @keyframes, hover, loaders, scroll-driven animations (animation-timeline), view transitions. Use para efeitos simples sem JavaScript.
---

# Animação em CSS

## Transition (de um estado a outro)
```css
.btn { transition: transform .2s ease, background-color .2s; }
.btn:hover { transform: translateY(-3px) scale(1.04); }
.btn:active { transform: scale(.97); }
```

## Keyframes (loop/sequência)
```css
@keyframes flutuar { 50% { transform: translateY(-12px); } }
.icone { animation: flutuar 3s ease-in-out infinite; }

@keyframes girar { to { rotate: 360deg; } }
.loader { width:40px; aspect-ratio:1; border:4px solid #ddd; border-top-color:#333; border-radius:50%; animation: girar .8s linear infinite; }
```
Entrada em cascata: `animation: entrar .6s both; animation-delay: calc(var(--i) * 80ms);` com `style="--i:2"`.

## Animação no scroll sem JS (Chrome/Edge/Safari 26+)
```css
@keyframes aparecer { from { opacity:0; translate: 0 40px; } }
.reveal { animation: aparecer linear both; animation-timeline: view(); animation-range: entry 0% cover 30%; }
.barra-progresso { animation: crescer linear; animation-timeline: scroll(); transform-origin: left; }
@keyframes crescer { from { scale: 0 1; } }
```
Para funcionar em todo navegador, prefira ScrollTrigger (skill `scroll-animacao`).

## Curvas boas
- Entrada: `cubic-bezier(.16,1,.3,1)` (expo out). Saída: `ease-in`. Durações 150–400 ms em UI.

## Regras
- Anime só `transform`, `translate`, `scale`, `rotate`, `opacity`, `filter`.
- Sempre:
```css
@media (prefers-reduced-motion: reduce) { *,*::before,*::after { animation-duration:.01ms!important; transition-duration:.01ms!important; } }
```
