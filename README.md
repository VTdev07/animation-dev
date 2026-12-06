# Animation Dev

Faz o Claude Code criar animações para sites em português: você descreve o efeito e ele monta a página pronta.

Ele sabe trabalhar com:
- **CSS**: efeito ao passar o mouse, loaders e transições simples.
- **GSAP**: sequências de animação e texto entrando letra por letra.
- **ScrollTrigger + Lenis**: animações que acontecem ao rolar a página, parallax e rolagem suave.
- **Three.js**: 3D, partículas e modelos .glb.

## Instalar
No Claude Code:
```
/plugin marketplace add VTdev07/animation-dev
/plugin install animation-dev@animation-dev
```
Sem GitHub, a partir de uma pasta no computador:
```
/plugin marketplace add /caminho/para/animation-dev
/plugin install animation-dev@animation-dev
```

## Usar
Peça em português, por exemplo:
- "faz um título que entra letra por letra"
- "quero um cubo 3D girando no fundo do site"
- "quando eu rolar, a imagem fica parada e o texto vai trocando"

O Claude cria os arquivos em `./animacoes/<nome>/index.html` e abre no navegador. Não precisa instalar nada além do Claude Code, porque as bibliotecas são carregadas da internet (CDN).

## Licença
O código deste plugin está sob a licença [MIT](LICENSE): pode usar, copiar e modificar à vontade, mantendo o aviso de licença.

As bibliotecas que as páginas carregam têm licenças próprias:
- **Three.js** e **Lenis**: MIT.
- **GSAP**: gratuito, inclusive para uso comercial, pela licença "Standard No Charge" da GreenSock/Webflow.

## Segurança
Veja [SECURITY.md](SECURITY.md). Em resumo: o plugin não usa chaves nem senhas e não envia dados para lugar nenhum.
