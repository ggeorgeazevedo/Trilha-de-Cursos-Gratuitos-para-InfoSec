# 🧩 Trilha — Application Security (AppSec)

> **Para quem:** desenvolvedores — e quem está disposto a virar um antes de virar AppSec.
> **Primeira vaga realista:** Analista de AppSec Jr. · Analista de Segurança Jr. · Dev com foco em segurança
> **Tempo:** do zero **15–18 meses** · vindo de dev **5–7 meses**
> **É porta de entrada?** **Não do zero.** De desenvolvedor, sim — e é excelente.

---

## ⚠️ Antes de começar

**1. AppSec é segurança de _aplicação_ — você precisa saber construir uma antes de saber quebrá-la.**
Não dá para revisar código sem saber ler código. Não dá para entender SQL
Injection sem saber escrever uma query. Por isso existe a **[base de
desenvolvimento](#base-de-desenvolvimento--se-você-ainda-não-programa)** abaixo,
e ela é a parte mais longa da trilha. **Não pule.** Se você já é desenvolvedor,
pule direto para os [Conhecimentos CORE](#-conhecimentos-core).

**2. Inglês técnico de leitura é pré-requisito real, não opcional.**
A partir do momento em que você abre a PortSwigger, praticamente todo o material
de qualidade é em inglês — OWASP, OpenSSF, Semgrep. Você não precisa falar,
precisa **ler**. Estude inglês em paralelo desde o primeiro dia, um pouco por
dia. Traduzir a página inteira funciona no começo e trava quando o conteúdo fica
técnico.

**3. O tempo real, partindo do zero, é de 15 a 18 meses — não 4.**
Roadmaps que prometem "AppSec em 3 meses" estão falando com quem já programa há
anos. Em ritmo de meio período (~10–15 h/semana), partindo do zero, o número
honesto passa de um ano. Saber disso agora evita você desistir no mês 5 achando
que o problema é você.

---

## ✅ Pré-requisitos

| Preciso saber | Degrau | Onde consigo |
|---|:--:|---|
| **Programar de verdade** — uma linguagem, bem | 3 · operar | [Base de desenvolvimento](#base-de-desenvolvimento--se-você-ainda-não-programa) abaixo |
| **HTTP e web** | 5 · quebrar | [Base Comum · B.2](../FOUNDATIONS.md#b2--http--preste-atenção-especial-aqui) + PortSwigger |
| **SQL** — escrever uma query, entender um JOIN | 4 · endurecer | [MySQL](https://www.cursoemvideo.com/curso/mysql/) · [Banco de Dados Relacionais](https://www.freecodecamp.org/portuguese/learn/relational-database) |
| **Git** — branch, PR, code review | 3 · operar | [Git e GitHub](https://www.cursoemvideo.com/curso/curso-de-git-e-github/) · [Learn Git Branching](https://learngitbranching.js.org/) |
| Vocabulário de segurança | 2 · usar | [Base Comum · Trilho C](../FOUNDATIONS.md#trilho-c--vocabulário-de-segurança) |
| Linux | 2 · usar | [Base Comum · A.1](../FOUNDATIONS.md#a1--linux--escolha-um-não-faça-os-três) |

**Não precisa:** Active Directory · SIEM · forense · nuvem a fundo · Kubernetes
no começo. Na [tabela de profundidade](../PREREQUISITES.md#até-onde-estudar-cada-coisa),
Windows/AD para AppSec é degrau **1**.

---

## 🎯 Conhecimentos CORE

| | Conhecimento | Degrau | Como adquirir |
|:--:|---|:--:|---|
| 🟥 | **Construir uma aplicação web completa** com autenticação | 3 | [Base de desenvolvimento](#base-de-desenvolvimento--se-você-ainda-não-programa) + projeto próprio |
| 🟥 | **Vulnerabilidades web** — achar, explorar, medir impacto, corrigir | 5 | [Web Security Academy](https://portswigger.net/web-security) |
| 🟥 | **OWASP Top 10** — apontando o código que causa e o que corrige | 4 | [OWASP Top 10](https://owasp.org/www-project-top-ten/) + laboratórios |
| 🟥 | **Secure coding** — escrever e revisar código resistente | 5 | [Developing Secure Software (LFD121)](https://training.linuxfoundation.org/training/developing-secure-software-lfd121/) |
| 🟥 | **Code review de segurança** — comentar um PR de forma útil | 4 | [Secure Code Game](https://github.com/skills/secure-code-game) + PRs reais |
| 🟥 | **Segurança de APIs** — REST, autenticação, autorização | 5 | [API Security Fundamentals](https://www.apisecuniversity.com/courses/api-security-fundamentals) |

---

## 📚 Cursos

### Base de desenvolvimento — se você ainda não programa

**~4 a 6 meses.** Este é o trecho que a maioria dos roadmaps de AppSec esquece —
e é o que separa quem entende de quem decora.

#### Lógica e uma linguagem (~6 semanas)

| Curso | Fornecedor | Idioma |
|---|---|:--:|
| [Python 3 — Mundo 1](https://www.cursoemvideo.com/curso/python-3-mundo-1/) | Curso em Vídeo | 🇧🇷 |
| [Python 3 — Mundo 2](https://www.cursoemvideo.com/curso/python-3-mundo-2/) | Curso em Vídeo | 🇧🇷 |
| [CS50x](https://cs50.harvard.edu/x/) — Harvard *(ou [CC50](https://materiais.napratica.org.br/cc50) em português)* | Harvard | 🇺🇸 / 🇧🇷 |

> **CS50x é opcional mas transformador.** É difícil e em inglês, porém ensina
> como o computador realmente funciona — memória, ponteiros, algoritmos —
> exatamente a base que faz buffer overflow, deserialização e race condition
> fazerem sentido depois. **CS50x e CC50 são o mesmo curso em dois idiomas:
> escolha um.** Se o inglês travar, faça só os Mundos 1 e 2 e siga em frente.

#### Front-end e o protocolo HTTP (~6 semanas)

| Curso | Fornecedor | Idioma |
|---|---|:--:|
| [HTML5 e CSS3 — Módulo 1](https://www.cursoemvideo.com/curso/html5-css3-modulo1/) | Curso em Vídeo | 🇧🇷 |
| [Design Responsivo para a Web](https://www.freecodecamp.org/portuguese/learn/responsive-web-design-v9) | freeCodeCamp | 🇧🇷 |
| [JavaScript](https://www.cursoemvideo.com/curso/javascript/) | Curso em Vídeo | 🇧🇷 |
| [HTTP — guia completo](https://developer.mozilla.org/pt-BR/docs/Web/HTTP) | MDN | 🇧🇷 |
| [Learn web development](https://developer.mozilla.org/en-US/docs/Learn_web_development) | MDN | 🇺🇸 |

> **Preste atenção especial em HTTP.** Request, response, header, cookie,
> sessão, status code, CORS, same-origin policy. Quase toda vulnerabilidade web
> é um mal-entendido sobre uma dessas coisas. Se você entender HTTP de verdade,
> a etapa seguinte fica três vezes mais fácil.

#### Banco de dados e SQL (~3 semanas)

| Curso | Fornecedor | Idioma |
|---|---|:--:|
| [MySQL](https://www.cursoemvideo.com/curso/mysql/) | Curso em Vídeo | 🇧🇷 |
| [Banco de Dados Relacionais](https://www.freecodecamp.org/portuguese/learn/relational-database) | freeCodeCamp | 🇧🇷 |

> Sem SQL, SQL Injection vira decoreba de payload. Com SQL, vira óbvio.

#### Git, GitHub e code review (~2 semanas)

| Curso | Fornecedor | Idioma |
|---|---|:--:|
| [Git e GitHub](https://www.cursoemvideo.com/curso/curso-de-git-e-github/) | Curso em Vídeo | 🇧🇷 |
| [Learn Git Branching](https://learngitbranching.js.org/) | Peter Cottle | 🇧🇷 |
| [GitHub Skills](https://skills.github.com/) | GitHub | 🇺🇸 |

### Web e OWASP (~2 meses)

| Curso | Fornecedor | Papel |
|---|---|---|
| [Web Security Academy](https://portswigger.net/web-security) | PortSwigger | 📘 curso + 🧪 labs na mesma plataforma |
| [OWASP Top 10](https://owasp.org/www-project-top-ten/) | OWASP | 📖 referência |
| [Hacker101](https://www.hacker101.com/) | HackerOne | 📘 curso |

> 🔁 **Faça o loop completo em cada vulnerabilidade.** Depois de resolver um lab
> da PortSwigger, volte no seu projeto e (a) introduza a mesma falha de
> propósito, (b) explore, (c) corrija. **Quem só resolve o lab aprende metade.**

### Secure coding e API (~2 meses)

| Curso | Fornecedor | Idioma |
|---|---|:--:|
| [Developing Secure Software (LFD121)](https://training.linuxfoundation.org/training/developing-secure-software-lfd121/) | OpenSSF / Linux Foundation | 🇺🇸 |
| [Secure Coding](https://academy.semgrep.dev/courses/secure-coding) | Semgrep Academy | 🇺🇸 |
| [Security Headers](https://academy.semgrep.dev/courses/security-headers) | Semgrep Academy | 🇺🇸 |
| [Secure Code Game](https://github.com/skills/secure-code-game) | GitHub | 🇺🇸 |
| [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/) | OWASP | 🇺🇸 |
| [API Security Fundamentals](https://www.apisecuniversity.com/courses/api-security-fundamentals) | APIsec University | 🇺🇸 |
| [OWASP API Security Top 10 and Beyond!](https://www.apisecuniversity.com/courses/owasp-api-security-top-10-and-beyond) | APIsec University | 🇺🇸 |
| [API Authentication Best Practices](https://www.apisecuniversity.com/courses/api-authentication) | APIsec University | 🇺🇸 |
| [API Security Mini Course](https://academy.semgrep.dev/courses/api-security-mini-course) | Semgrep Academy | 🇺🇸 |
| [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/) | OWASP | 📖 use como checklist de revisão, não leia inteiro |

---

## 🧪 Laboratórios

| Lab | O que treinar |
|---|---|
| [Web Security Academy — labs](https://portswigger.net/web-security/all-labs) | Todos os *Apprentice* e a maior parte dos *Practitioner* |
| [OWASP Juice Shop](https://owasp.org/www-project-juice-shop/) | Aplicação inteira, vulnerabilidades encadeadas |
| [OWASP WebGoat](https://owasp.org/www-project-webgoat/) | Explicação guiada de cada falha |
| [Secure Code Game](https://github.com/skills/secure-code-game) | Code review seguro no navegador — tem temporadas de LLM e Agentic AI |
| [Hacker101 CTF](https://ctf.hacker101.com/) | Achar sem roteiro |
| [picoCTF](https://picoctf.org/) | Rampa de entrada em CTF |

### 🛑 Pare de fazer curso aqui

> **Depois do OWASP Top 10 e dos labs Apprentice da PortSwigger: pare.**
> Não faça outro curso introdutório de segurança web. Volte ao **seu próprio
> projeto**, introduza a falha, explore e corrija.
>
> AppSec é a única trilha em que o laboratório e o código são a mesma coisa —
> e é por isso que quem tem uma aplicação própria aprende três vezes mais rápido.

---

## 🛠️ Projeto obrigatório

**Uma aplicação web que você construiu, quebrou e consertou.**

1. **Construa** uma aplicação com cadastro e login, que salva dados num banco e
   mostra só os dados do usuário logado. Flask, Django, Node/Express — tanto faz.
2. **Quebre-a de propósito.** Introduza SQLi, IDOR, XSS e uma falha de
   autenticação. Explore cada uma e documente com evidência.
3. **Conserte cada uma** e explique, no README, *por que* a correção funciona.
4. **Automatize:** um GitHub Actions que roda [Semgrep](https://semgrep.dev/) e
   [Trivy](https://trivy.dev/docs) a cada push e **falha o build** em achado de
   severidade alta.
5. **Modele as ameaças** do seu próprio projeto no
   [OWASP Threat Dragon](https://owasp.org/www-project-threat-dragon/).

Esse projeto é o divisor de águas. Depois dele, quando você estudar IDOR você vai
pensar *"ah, é aquele `WHERE user_id = ?` que eu esqueci"* — e não *"que sigla é essa"*.

---

## 🟧 Should — depois do projeto, não antes

- **DevSecOps no pipeline** — [Secure Guardrails](https://academy.semgrep.dev/courses/secure-guardrails) · [Semgrep Custom Rules Level 1](https://academy.semgrep.dev/courses/custom-rules)
- **Resposta a incidente para devs** — [Incident Response for Software Developers](https://academy.semgrep.dev/courses/Incident-response-for-devs)
- **Ferramentas**: [Semgrep](https://semgrep.dev/) · [CodeQL](https://codeql.github.com/docs/) · [Trivy](https://trivy.dev/docs) · [OWASP Dependency-Check](https://owasp.org/www-project-dependency-check/) · [OWASP ZAP](https://www.zaproxy.org/)
- **Identidade** — [OAuth 2.0 Simplified](https://www.oauth.com/), porque metade dos bugs de autorização mora aqui
- **Portfólio** — writeups, PRs de segurança aceitos em projetos abertos, [HackerOne](https://hackerone.com/) e [Bugcrowd](https://www.bugcrowd.com/)

---

## 🔬 Deep dive

**Não é caminho crítico.**

- 🟨 **[OWASP SAMM Fundamentals](https://owaspsamm.thinkific.com/courses/samm)** — maturidade de programa. Útil quando você já governa uma área de desenvolvimento, inútil antes
- 🟨 **[Securing API Servers](https://www.apisecuniversity.com/courses/securing-api-servers)** · **[Start Left: API SecDevOps](https://www.apisecuniversity.com/courses/start-left-api-secdevops)**
- 🟨 **[Trilha de AI & LLM Security](ai-security.md)** — bom diferencial **depois** de AppSec, nunca antes
- ⬜ **[Trilha de DevSecOps](devsecops.md)** — a evolução natural
- ⬜ **Criptografia aplicada** — [Crypto 101](https://www.crypto101.io/) · [Cryptopals](https://cryptopals.com/)

---

## 📈 Próximo nível profissional

```text
AppSec Jr.  ──┬──►  AppSec pleno / Product Security  (arquitetura, threat model)
              ├──►  DevSecOps / Security Engineering (pipeline, plataforma)
              ├──►  Pentester web / Bug Bounty       (ofensiva)
              └──►  AI / LLM Security                (novo, escasso, bem pago)
```

Muita gente entra em AppSec **por dentro**: vira dev primeiro, depois migra. É um
caminho legítimo e às vezes mais rápido do que tentar entrar direto.

---

## ✅ Checkpoint

**Você está pronto para se candidatar quando…**

- [ ] Consigo construir uma aplicação web com autenticação, do zero, sem tutorial
- [ ] Explico cada item do OWASP Top 10 apontando o código que causa **e** o que corrige
- [ ] Completei os labs *Apprentice* e a maior parte dos *Practitioner* da PortSwigger
- [ ] Já revisei um PR real e apontei um risco de segurança de forma útil
- [ ] Tenho um pipeline CI rodando SAST e SCA em um projeto meu, que falha o build
- [ ] Fiz pelo menos um threat model completo
- [ ] Tenho 5+ writeups públicos
- [ ] Leio documentação técnica em inglês sem tradutor

Não precisa de todos para começar a se candidatar — mas se você tem menos de
quatro, é cedo.

---

📌 Achou um recurso gratuito e oficial que deveria estar aqui?
Veja [como contribuir](../CONTRIBUTING.md).
