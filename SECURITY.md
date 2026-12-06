# Segurança

- O plugin não pede, não guarda e não envia chaves, senhas ou dados pessoais.
- Os scripts (`doctor.py`) só **leem** a versão de programas instalados (node, npm, git, python). Não instalam nada nem acessam a internet.
- As páginas criadas carregam bibliotecas oficiais pelo CDN jsDelivr (GSAP, Three.js, Lenis) com a versão principal fixada.
- Nunca coloque arquivos `.env` ou chaves na pasta do projeto. O `.gitignore` já bloqueia os mais comuns.

## Reportar um problema
Abra uma *issue* no GitHub com o título começando por `[segurança]` ou, se for sensível, use "Report a vulnerability" na aba **Security** do repositório.
