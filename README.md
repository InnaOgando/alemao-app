# Alemão Diário

App web (PWA) para aprender alemão (com formas suíças) a partir do português.

- **App:** `index.html` (HTML + JS, sem build). Publicada na Cloudflare Pages a partir deste repositório.
- **Contas e dados:** Supabase (projeto «Being Again»), tabelas `lang_*` com Row Level Security: cada pessoa só vê os seus dados.
- **Lições:** o curso base está em `lang_course_lessons`. Ao concluir um dia, a função `lang_complete_day` desbloqueia o dia seguinte na conta da pessoa (`lang_user_lessons`).

## Fases
1. Base: contas, curso, progresso, erros (este repositório)
2. Treino: revisão espaçada dos erros, lembretes
3. Professor IA: Cloudflare Worker + API Claude
4. Pagamentos
5. Mais cursos
