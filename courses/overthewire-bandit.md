# OverTheWire — Bandit

- **Fornecedor:** OverTheWire
- **Link oficial:** https://overthewire.org/wargames/bandit/
- **id no catálogo:** `overthewire-bandit`
- **Carga horária:**
- **Última validação:** 2026-08-25

## Descrição

Wargame gratuito voltado a iniciantes absolutos, ativo há mais de uma década.
Você se conecta por SSH a um servidor e avança de nível resolvendo um desafio de
linha de comando por vez — cada nível entrega a senha do próximo.

É o antídoto direto do problema mais comum de quem começa:
**"fiz três cursos de Linux e não sei usar Linux."**

## Pré-requisitos

Um cliente SSH e disposição para errar. Recomendado fazer **em paralelo** com um
curso de Linux, não depois dele.

## Competências desenvolvidas

Usar o terminal sem tutorial; ler `man`; encontrar arquivos por nome, tamanho,
permissão e conteúdo; encadear comandos; lidar com nomes de arquivo hostis;
entender permissão, SUID e redirecionamento; **e, principalmente, destravar
sozinho** — que é a habilidade real.

## Como usar

Um nível por dia é ritmo suficiente. Os primeiros ~20 níveis cobrem o que a
[Base Comum](../FOUNDATIONS.md) precisa. Quando travar: leia o `man` da última
ferramenta citada antes de procurar a resposta pronta — é ali que o aprendizado
acontece.

## Em quais trilhas aparece

| Trilha | Peso |
|---|---|
| [Base Comum](../FOUNDATIONS.md) | 🟥 núcleo — item 3 dos 8 |
| [Pentest](../paths/pentest.md) | 🟥 Must |
| Todas as demais | 🟧 Should |

## Tecnologias abordadas

SSH, bash, `grep`, `find`, `file`, `xxd`, `tar`, `nc`, `openssl`, permissões, SUID.

## Tags

linux, terminal, ssh, prática, wargame, core, iniciante
