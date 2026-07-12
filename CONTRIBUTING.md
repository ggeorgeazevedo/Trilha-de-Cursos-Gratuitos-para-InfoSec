# 🤝 Como contribuir

Obrigado por ajudar a construir a melhor curadoria de cursos gratuitos de InfoSec em português! Contribuições de qualidade são o que mantêm este projeto vivo.

## ✅ Critérios de inclusão

Um curso só entra se for:

- **Oficial** — do provedor/autor original, não reupload.
- **Gratuito** — 100% gratuito, _audit_ (grátis sem certificado) ou _freemium_ com conteúdo relevante grátis. Deixe o tipo claro.
- **Atualizado e mantido** — nada obsoleto ou abandonado.
- **Acessível** — link direto e **funcionando** (sem paywall escondido).
- **De boa reputação** — reconhecido pela comunidade ou por especialistas.

## 🚫 Critérios de exclusão

Nunca serão aceitos:

- Cursos **pagos** ou com certificado pago obrigatório apresentados como gratuitos.
- **Pirataria**, reuploads ou material sem autorização do autor.
- **Links quebrados**, cursos removidos ou descontinuados.
- Spam, conteúdo de baixa qualidade ou autopromoção sem valor real.

## 📝 Modelo de ficha do curso

Ao sugerir um curso, forneça o máximo destes campos (quanto mais completo, mais rápido entra):

```yaml
nome:                 # Nome oficial do curso
descricao:            # 1-2 frases sobre o que ensina
idioma:               # Português | Inglês | Espanhol
nivel:                # Iniciante | Intermediário | Avançado
carga_horaria:        # ex: 6h, ~20h, autoinstrucional (deixe em branco se não souber — não invente)
certificado:          # Sim | Não
gratuito:             # 100% Gratuito | Audit | Freemium
categoria:            # ex: AppSec, Cloud Security, Blue Team...
fornecedor:           # ex: OWASP, Cisco, PortSwigger
link_oficial:         # URL direta e funcionando
ultima_validacao:     # AAAA-MM-DD (data em que você confirmou que o link funciona)
tags:                 # ex: [web, sqli, owasp]
pre_requisitos:       # ex: Linux básico, lógica de programação
competencias:         # o que a pessoa sai sabendo
tecnologias:          # ex: Burp Suite, Python, Docker
```

> ⚠️ **Não invente dados.** Se não tiver certeza de um campo (carga horária, certificado), deixe em branco ou marque `a validar`. É melhor um campo vazio do que uma informação errada.

## 🔧 Como enviar

1. **Sugestão rápida:** abra uma [issue de sugestão de curso](.github/ISSUE_TEMPLATE/sugerir-curso.md).
2. **Pull Request:** edite a tabela da categoria correta no `README.md` (ou o roadmap adequado), mantendo o formato das colunas, e siga o [modelo de PR](.github/PULL_REQUEST_TEMPLATE.md).

## 🎨 Padrões

- **Markdown:** GitHub Flavored Markdown, compatível com `markdownlint`.
- **Estilo:** siga o formato das tabelas existentes (colunas, emojis de idioma/nível/tipo).
- **Ordem:** dentro de cada tabela, priorize por nível (iniciante → avançado) e relevância.
- **Links:** sempre a URL **oficial**; o CI de _link check_ vai reprovar links quebrados.

Toda contribuição passa por revisão. Seja gentil, específico e cite a fonte oficial. 💜
