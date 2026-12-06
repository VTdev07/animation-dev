---
name: animation-dev
description: Estúdio de animação para web em português. Use sempre que a pessoa pedir animação, efeito, movimento, transição, 3D, Three.js, GSAP, ScrollTrigger, Lenis, parallax, animação no scroll, hover animado, texto animado, partículas, loader, página animada, site animado ou landing page com movimento — mesmo sem dizer "skill".
---

# Animation Dev — roteador

Esta skill escolhe a técnica certa, carrega a skill dela e segue as instruções à risca.
`$ROOT` = pasta desta skill. Modelos prontos em `$ROOT/modelos/`.

## Passo 0 — diagnóstico (uma vez por sessão)
Rode `python3 "$ROOT/scripts/doctor.py"` (Windows: `python`). Ele diz se tem Node, npm e navegador.
Sem Node? Tudo funciona igual usando CDN num único `index.html` — é o padrão para iniciantes.

## Passo 1 — escolher a técnica

| Pedido | Use | Carregue |
|---|---|---|
| Hover, botão, fade, loader simples, transição pequena | **CSS** | skill `animation-dev:css-animacao` |
| Sequência de movimentos, texto entrando letra por letra, timeline, intro de site | **GSAP** | skill `animation-dev:gsap` |
| Coisas acontecendo ao rolar a página, parallax, seção fixa, rolagem suave | **ScrollTrigger + Lenis** | skill `animation-dev:scroll-animacao` (usa GSAP) |
| 3D: objeto girando, cena, partículas, modelo .glb, fundo 3D | **Three.js** | skill `animation-dev:threejs` |

Regras:
- Sempre a técnica MAIS SIMPLES que resolve. CSS > GSAP > Three.js.
- Pode combinar (ex.: cena Three.js + câmera mexendo no scroll com ScrollTrigger).
- Ambíguo? Faça UMA pergunta curta com 2 opções.

## Passo 2 — executar
1. Comece copiando um modelo de `$ROOT/modelos/` para uma pasta nova `./animacoes/<nome>/` (nunca edite o modelo).
2. Um arquivo `index.html` só, com bibliotecas via CDN (jsDelivr), salvo se a pessoa já tiver projeto com npm/Vite.
3. Abra no navegador para mostrar (`open index.html` no Mac, `start index.html` no Windows). Three.js com `.glb` precisa de servidor: `npx serve` ou `python3 -m http.server`.
4. Sempre respeite `prefers-reduced-motion` e anime só `transform` e `opacity` (fica liso).
5. Explique no final, em português simples, o que cada parte do código faz — a pessoa está aprendendo.
6. Responda sempre em português.

## Modelos
- `modelos/gsap-basico.html` — timeline de entrada
- `modelos/scroll-basico.html` — ScrollTrigger + Lenis
- `modelos/three-basico.html` — cubo 3D girando com luz e mouse
