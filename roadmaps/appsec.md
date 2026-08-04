# 🧩 Roadmap — Application Security (AppSec)

Trilha para sair **do zero absoluto** — sem saber programar — até um nível pronto para atuar em AppSec/DevSecOps. Todos os cursos são gratuitos e a maioria está na [lista principal](../README.md).

---

## ⚠️ Leia isto antes de começar

**Este roadmap assume que você não sabe nada.** Se você já é desenvolvedor, pule direto para o [Nível 1](#nível-1--fundamentos-de-segurança).

Três coisas honestas antes de investir seu tempo:

**1. AppSec é segurança de _aplicação_ — você precisa saber construir uma antes de saber quebrá-la.**
Não dá pra revisar código sem saber ler código. Não dá pra entender SQL Injection sem saber escrever uma query. Por isso existe o **Nível 0**, e ele é a parte mais longa da trilha. Não pule.

**2. Inglês técnico de leitura é pré-requisito real, não opcional.**
A partir do Nível 2, praticamente todo o material de qualidade é em inglês (PortSwigger, OWASP, OpenSSF, Semgrep). Você não precisa falar — precisa **ler**. Estude inglês em paralelo desde o Nível 0, um pouco por dia. Traduzir a página inteira funciona no começo, mas trava quando o conteúdo fica técnico.

**3. O tempo real é de 12 a 18 meses, não 4.**
Roadmaps que prometem "AppSec em 3 meses" estão falando com quem já programa há anos. Partindo do zero, em ritmo de meio período (~10–15h/semana), o número honesto é mais de um ano. Saber disso agora evita você desistir no mês 5 achando que o problema é você.

---

## 🗺️ Visão geral

| Nível | Tema | Duração (meio período) | Acumulado |
|:--:|---|:--:|:--:|
| **0** | Base de desenvolvimento | ~4–6 meses | 4–6 meses |
| **1** | Fundamentos de segurança | ~1 mês | 5–7 meses |
| **2** | Web & OWASP | ~2 meses | 7–9 meses |
| **3** | Secure Coding & API | ~2 meses | 9–11 meses |
| **4** | DevSecOps na prática | ~2 meses | 11–13 meses |
| **5** | Portfólio & primeira vaga | ~2–4 meses | **13–17 meses** |

> Se você estuda em tempo integral, corte pela metade. Se estuda 5h/semana, dobre. O que não muda é a **ordem**.

---

## Nível 0 — Base de desenvolvimento (🟢 ~4–6 meses)

**Objetivo:** conseguir construir e ler uma aplicação web completa. Este é o nível que a maioria dos roadmaps de AppSec esquece — e é o que separa quem entende de quem decora.

### 0.1 — Lógica e uma linguagem (~6 semanas)

| Curso | Fornecedor | Idioma | Nível | Cert. | Tipo |
|---|---|:--:|:--:|:--:|:--:|
| [Python 3 — Mundo 1](https://www.cursoemvideo.com/curso/python-3-mundo-1/) | Curso em Vídeo | 🇧🇷 | 🟢 | ❌ | 🎧 |
| [Python 3 — Mundo 2](https://www.cursoemvideo.com/curso/python-3-mundo-2/) | Curso em Vídeo | 🇧🇷 | 🟢 | ❌ | 🎧 |
| [CS50x — Introduction to Computer Science](https://cs50.harvard.edu/x/) | Harvard | 🇺🇸 | 🟡 | ✅ | 💯 |

> **CS50x é opcional mas transformador.** É difícil e em inglês, porém ensina como o computador realmente funciona (memória, ponteiros, algoritmos) — exatamente a base que faz buffer overflow, deserialização e race condition fazerem sentido depois. Se o inglês travar, faça só os Mundos 1 e 2 do Curso em Vídeo e siga em frente.

### 0.2 — Front-end e o protocolo HTTP (~6 semanas)

| Curso | Fornecedor | Idioma | Nível | Cert. | Tipo |
|---|---|:--:|:--:|:--:|:--:|
| [HTML5 e CSS3 — Módulo 1](https://www.cursoemvideo.com/curso/html5-css3-modulo1/) | Curso em Vídeo | 🇧🇷 | 🟢 | ❌ | 🎧 |
| [Design Responsivo para a Web](https://www.freecodecamp.org/portuguese/learn/responsive-web-design-v9) | freeCodeCamp | 🇧🇷 | 🟢 | ✅ | 💯 |
| [JavaScript](https://www.cursoemvideo.com/curso/javascript/) | Curso em Vídeo | 🇧🇷 | 🟢 | ❌ | 🎧 |
| [HTTP — guia completo](https://developer.mozilla.org/pt-BR/docs/Web/HTTP) | MDN / Mozilla | 🇧🇷 | 🟢 | ❌ | 💯 |
| [Learn web development](https://developer.mozilla.org/en-US/docs/Learn_web_development) | MDN / Mozilla | 🇺🇸 | 🟢 | ❌ | 💯 |

> **Preste atenção especial em HTTP.** Request, response, header, cookie, sessão, status code, CORS, same-origin policy. Quase toda vulnerabilidade web é um mal-entendido sobre uma dessas coisas. Se você entender HTTP de verdade, o Nível 2 fica três vezes mais fácil.

### 0.3 — Banco de dados e SQL (~3 semanas)

| Curso | Fornecedor | Idioma | Nível | Cert. | Tipo |
|---|---|:--:|:--:|:--:|:--:|
| [MySQL](https://www.cursoemvideo.com/curso/mysql/) | Curso em Vídeo | 🇧🇷 | 🟢 | ❌ | 🎧 |
| [Banco de Dados Relacionais](https://www.freecodecamp.org/portuguese/learn/relational-database) | freeCodeCamp | 🇧🇷 | 🟢 | ✅ | 💯 |

> Sem SQL, SQL Injection vira decoreba de payload. Com SQL, vira óbvio.

### 0.4 — Git, GitHub e code review (~2 semanas)

| Curso | Fornecedor | Idioma | Nível | Cert. | Tipo |
|---|---|:--:|:--:|:--:|:--:|
| [Git e GitHub](https://www.cursoemvideo.com/curso/curso-de-git-e-github/) | Curso em Vídeo | 🇧🇷 | 🟢 | ❌ | 🎧 |
| [Learn Git Branching](https://learngitbranching.js.org/) | Peter Cottle (OSS) | 🇧🇷 | 🟢 | ❌ | 💯 |
| [GitHub Skills](https://skills.github.com/) | GitHub | 🇺🇸 | 🟢 | ❌ | 💯 |

### 0.5 — Projeto obrigatório (~3 semanas)

Não é curso — é **entrega**. Construa você mesmo, do zero:

> **Uma aplicação web com cadastro e login, que salva dados num banco e mostra só os dados do usuário logado.** Pode ser Flask, Django, Node/Express — o que preferir. Suba no GitHub com README.

Esse projeto é o divisor de águas. Depois dele, quando você estudar IDOR você vai pensar *"ah, é aquele `WHERE user_id = ?` que eu esqueci"*, e não *"que sigla é essa"*.

**Avance quando:** conseguir explicar, sem consultar, o que acontece entre digitar uma URL e a página aparecer — e tiver seu projeto no ar ou rodando localmente.

---

## Nível 1 — Fundamentos de segurança (🟢 ~1 mês)

**Objetivo:** aprender o vocabulário e o modelo mental de segurança antes de mergulhar em vulnerabilidades.

| Curso | Fornecedor | Idioma | Nível | Cert. | Tipo |
|---|---|:--:|:--:|:--:|:--:|
| [Introdução à Cibersegurança](https://www.netacad.com/pt/courses/introduction-to-cybersecurity?courseLang=pt-BR) | Cisco | 🇧🇷 | 🟢 | ✅ | 💯 |
| [Linux 100: Fundamentals](https://tcm-sec.com/academy/linux-100-fundamentals/) | TCM Security | 🇺🇸 | 🟢 | ✅ | 💯 |

**Competências:** CIA (confidencialidade, integridade, disponibilidade), superfície de ataque, autenticação vs. autorização, linha de comando Linux.

**Avance quando:** conseguir explicar a diferença entre autenticação e autorização com um exemplo do seu próprio projeto do Nível 0.

---

## Nível 2 — Web & OWASP (🟡 ~2 meses)

**Objetivo:** dominar as vulnerabilidades web mais comuns — encontrando, explorando e entendendo a correção de cada uma.

| Curso | Fornecedor | Idioma | Nível | Cert. | Tipo |
|---|---|:--:|:--:|:--:|:--:|
| [OWASP Top 10](https://owasp.org/www-project-top-ten/) | OWASP | 🇺🇸 | 🟢 | ❌ | 💯 |
| [Web Security Academy](https://portswigger.net/web-security) | PortSwigger | 🇺🇸 | 🟡 | ❌ | 💯 |
| [OWASP Juice Shop](https://owasp.org/www-project-juice-shop/) | OWASP | 🇺🇸 | 🟡 | ❌ | 💯 |
| [Hacker101](https://www.hacker101.com/) | HackerOne | 🇺🇸 | 🟢 | ❌ | 💯 |

**Competências:** SQLi, XSS, SSRF, IDOR, CSRF, path traversal, falhas de autenticação — identificar, explorar, medir impacto e propor mitigação.

> 🔁 **Faça o loop completo em cada vulnerabilidade.** Depois de resolver um lab da PortSwigger, volte no seu projeto do Nível 0 e (a) introduza a mesma falha de propósito, (b) explore, (c) corrija. Quem só resolve o lab aprende metade.

**Avance quando:** tiver completado todos os labs "Apprentice" e a maior parte dos "Practitioner" da PortSwigger — e conseguir explicar cada falha do OWASP Top 10 apontando o trecho de código que a causa.

---

## Nível 3 — Secure Coding & API (🟡 ~2 meses)

**Objetivo:** virar a chave de "encontrar bug" para "escrever, revisar e corrigir código seguro". É aqui que AppSec se separa de pentest.

| Curso | Fornecedor | Idioma | Nível | Cert. | Tipo |
|---|---|:--:|:--:|:--:|:--:|
| [Developing Secure Software (LFD121)](https://openssf.org/training/courses/) | OpenSSF / Linux Foundation | 🇺🇸 | 🟡 | ✅ | 💯 |
| [Secure Coding](https://academy.semgrep.dev/courses/secure-coding) | Semgrep Academy | 🇺🇸 | 🟢 | ✅ | 💯 |
| [Secure Code Game](https://github.com/skills/secure-code-game) | GitHub | 🇺🇸 | 🟡 | ❌ | 💯 |
| [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/) | OWASP | 🇺🇸 | 🟡 | ❌ | 💯 |
| [API Security Fundamentals](https://www.apisecuniversity.com/courses/api-security-fundamentals) | APIsec University | 🇺🇸 | 🟢 | ✅ | 💯 |
| [OWASP API Security Top 10 and Beyond!](https://www.apisecuniversity.com/courses/owasp-api-security-top-10-and-beyond) | APIsec University | 🇺🇸 | 🟡 | ✅ | 💯 |
| [API Authentication Best Practices](https://www.apisecuniversity.com/courses/api-authentication) | APIsec University | 🇺🇸 | 🟡 | ✅ | 💯 |
| [API Security Mini Course](https://academy.semgrep.dev/courses/api-security-mini-course) | Semgrep Academy | 🇺🇸 | 🟡 | ✅ | 💯 |
| [Security Headers](https://academy.semgrep.dev/courses/security-headers) | Semgrep Academy | 🇺🇸 | 🟢 | ✅ | 💯 |
| [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/) | OWASP | 🇺🇸 | 🔴 | ❌ | 💯 |

**Competências:** code review seguro, defesa em profundidade, validação e sanitização, criptografia aplicada, segurança de APIs REST/GraphQL, uso do ASVS como checklist.

**Avance quando:** conseguir revisar um pull request real de um projeto open source e escrever um comentário útil apontando um risco mapeado ao OWASP Top 10 ou ao ASVS.

---

## Nível 4 — DevSecOps na prática (🔴 ~2 meses)

**Objetivo:** automatizar segurança no pipeline. **Aqui você usa ferramenta de verdade** — não só assiste a aula sobre ela.

### Cursos

| Curso | Fornecedor | Idioma | Nível | Cert. | Tipo |
|---|---|:--:|:--:|:--:|:--:|
| [Secure Guardrails](https://academy.semgrep.dev/courses/secure-guardrails) | Semgrep Academy | 🇺🇸 | 🟡 | ✅ | 💯 |
| [Semgrep Custom Rules Level 1](https://academy.semgrep.dev/courses/custom-rules) | Semgrep Academy | 🇺🇸 | 🟡 | ✅ | 💯 |
| [Incident Response for Software Developers](https://academy.semgrep.dev/courses/Incident-response-for-devs) | Semgrep Academy | 🇺🇸 | 🟡 | ✅ | 💯 |
| [OWASP SAMM Fundamentals](https://owaspsamm.thinkific.com/courses/samm) | OWASP | 🇺🇸 | 🟡 | ✅ | 💯 |
| [DevSecOps](https://app.cybrary.it/browse/course/devsecops) | Cybrary | 🇺🇸 | 🟡 | — | 🔓 |

### Ferramentas — instale e rode em código real

| Ferramenta | Para quê | Link |
|---|---|---|
| **Semgrep** | SAST — encontrar padrões inseguros no código | [semgrep.dev](https://semgrep.dev/) |
| **CodeQL** | SAST por consulta — tratar código como banco de dados | [codeql.github.com/docs](https://codeql.github.com/docs/) |
| **Trivy** | SCA + IaC — vulnerabilidades em dependências, imagens e Terraform | [trivy.dev/docs](https://trivy.dev/docs) |
| **OWASP Dependency-Check** | SCA clássico, muito usado em empresa | [owasp.org/www-project-dependency-check](https://owasp.org/www-project-dependency-check/) |
| **OWASP ZAP** | DAST — varredura dinâmica em aplicação rodando | [zaproxy.org](https://www.zaproxy.org/) |
| **OWASP Threat Dragon** | Threat modeling — desenhar e analisar ameaças de um design | [owasp.org/www-project-threat-dragon](https://owasp.org/www-project-threat-dragon/) |

> 🛠️ **Entrega do nível:** monte um GitHub Actions no seu projeto do Nível 0 que rode Semgrep + Trivy a cada push e falhe o build em achado de severidade alta. Depois faça um threat model do mesmo projeto no Threat Dragon. Isso é literalmente parte do trabalho de um analista de AppSec júnior.

**Competências:** SAST/DAST/SCA em CI/CD, escrita de regra customizada, triagem de falso positivo, threat modeling, maturidade de programa (SAMM).

> ⚠️ Cursos marcados 🔓 (Cybrary) são _freemium_ — o acesso gratuito pode mudar sem aviso. Priorize os 💯.

---

## Nível 5 — Portfólio e primeira vaga (🟡 ~2–4 meses, em paralelo)

**Objetivo:** transformar estudo em evidência. Ninguém contrata certificado de curso gratuito — contrata quem mostra o que sabe fazer.

**Comece isto já no Nível 3, não depois de terminar tudo.**

- **Writeups.** Escreva sobre cada lab e CTF que resolver. Explique o raciocínio, não só o payload. Blog, GitHub Pages ou Dev.to — o formato importa menos que a constância.
- **Contribua com open source.** Reporte e corrija falhas em projetos pequenos. Um PR de segurança aceito vale mais que dez certificados.
- **Bug bounty de verdade.** [HackerOne](https://hackerone.com/) e [Bugcrowd](https://www.bugcrowd.com/) têm programas abertos. Espere meses até o primeiro achado válido — isso é normal.
- **CTFs.** [picoCTF](https://picoctf.org/) para começar, depois [Hack The Box](https://www.hackthebox.com/) e [TryHackMe](https://tryhackme.com/).
- **Um repositório-vitrine.** Seu projeto do Nível 0 com pipeline de segurança, threat model e um README explicando as decisões. Isso é o seu portfólio.
- **Cargos de entrada realistas:** Analista de AppSec Jr., Analista de Segurança Jr., Desenvolvedor com foco em segurança, Analista de SOC Jr. Muita gente entra em AppSec **por dentro** — vira dev primeiro, depois migra. É um caminho legítimo e às vezes mais rápido.

---

## 🎁 Bônus — AI & LLM Security

Campo novo, pouca gente sabe, demanda crescendo. Bom diferencial depois do Nível 3.

- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/) — OWASP
- [Building Security into AI](https://www.apisecuniversity.com/courses/building-security-into-ai) — APIsec University
- [Secure Code Game](https://github.com/skills/secure-code-game) — GitHub (tem temporadas de LLM Security e Agentic AI)

---

## ✅ Checklist — você está pronto para se candidatar quando…

- [ ] Consegue construir uma aplicação web com autenticação, do zero, sem tutorial
- [ ] Explica cada item do OWASP Top 10 apontando o código que causa e o código que corrige
- [ ] Completou os labs Apprentice e Practitioner da PortSwigger
- [ ] Já revisou um PR real e apontou um risco de segurança
- [ ] Tem um pipeline CI rodando SAST e SCA em um projeto seu
- [ ] Fez pelo menos um threat model completo
- [ ] Tem 5+ writeups públicos
- [ ] Lê documentação técnica em inglês sem tradutor

Não precisa de todos para começar a se candidatar — mas se você tem menos de quatro, é cedo.

---

📌 Achou um curso gratuito e oficial que deveria estar aqui? Veja [como contribuir](../CONTRIBUTING.md).
