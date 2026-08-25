# ⚙️ Trilha — DevSecOps / Security Engineering

> **Para quem:** desenvolvedores e pessoas de plataforma que querem automatizar segurança no ciclo de desenvolvimento.
> **Primeira vaga realista:** Engenheiro de Segurança / DevSecOps — normalmente **a segunda vaga**, não a primeira.
> **Tempo:** do zero **18–24 meses** · de dev **~5 meses** · de infra/plataforma **~7 meses**
> **É porta de entrada?** **Não.** É a barra mais alta entre as trilhas "normais".

---

## ⚠️ Antes de começar

**1. Esta trilha pede AppSec inteira como pré-requisito — mais infraestrutura.**
Não é uma alternativa mais fácil a AppSec; é AppSec **mais** pipeline, containers,
IaC e nuvem. Se você está escolhendo entre as duas para a primeira vaga, escolha
[AppSec](appsec.md) e chegue aqui depois. É o caminho mais curto para o mesmo lugar.

**2. Ferramenta não é a habilidade. Triagem é.**
Instalar SAST é fácil e leva uma tarde. O trabalho de verdade é decidir o que
quebra o build, o que vira ticket e o que é falso positivo — e aguentar a
conversa com o time de desenvolvimento sobre isso. Um scanner mal calibrado é
pior que scanner nenhum, porque ensina o time a ignorar segurança.

**3. Você vai passar mais tempo convencendo do que configurando.**
DevSecOps é uma função de plataforma: você entrega guardrails que outras pessoas
usam. Se elas contornarem, você falhou, mesmo com a ferramenta rodando. A
habilidade que ninguém coloca no roadmap é **fazer o caminho seguro ser o caminho fácil**.

---

## ✅ Pré-requisitos

| Preciso saber | Degrau | Onde consigo |
|---|:--:|---|
| **Programar** — de verdade, uma linguagem | 4 · endurecer | [AppSec · base de desenvolvimento](appsec.md#base-de-desenvolvimento--se-você-ainda-não-programa) |
| **AppSec** — OWASP, secure coding, revisão | 5 · quebrar | [trilha de AppSec](appsec.md) |
| **Git e CI/CD** | 5 · internals | [Git e GitHub](https://www.cursoemvideo.com/curso/curso-de-git-e-github/) · [GitHub Skills](https://skills.github.com/) |
| **Linux** — operar e endurecer | 4 · endurecer | [Base Comum · A.1](../FOUNDATIONS.md#a1--linux--escolha-um-não-faça-os-três) |
| Containers e nuvem | 4 · endurecer | [LFS158](https://training.linuxfoundation.org/training/introduction-to-kubernetes/) · [trilha de Cloud](cloud-security.md) |

**Não precisa:** forense · engenharia reversa · Active Directory · pentest de rede.

---

## 🎯 Conhecimentos CORE

| | Conhecimento | Degrau | Como adquirir |
|:--:|---|:--:|---|
| 🟥 | **AppSec** — a trilha inteira é pré-requisito | 5 | [trilha de AppSec](appsec.md) |
| 🟥 | **SAST/SCA/DAST no pipeline** — e quando quebrar o build | 5 | [Secure Guardrails](https://academy.semgrep.dev/courses/secure-guardrails) + [Semgrep](https://semgrep.dev/) + [Trivy](https://trivy.dev/docs) |
| 🟥 | **Regra customizada** — o scanner genérico nunca basta | 4 | [Semgrep Custom Rules Level 1](https://academy.semgrep.dev/courses/custom-rules) |
| 🟥 | **Triagem de falso positivo** — e a conversa com o time | 5 | Prática num repositório real |
| 🟥 | **Threat modeling** — antes do código, não depois | 4 | [OWASP Threat Dragon](https://owasp.org/www-project-threat-dragon/) |
| 🟥 | **Cadeia de suprimentos** — dependência, imagem, artefato | 4 | [Developing Secure Software (LFD121)](https://training.linuxfoundation.org/training/developing-secure-software-lfd121/) |

---

## 📚 Cursos

### Base de segurança de aplicação

1. **[Developing Secure Software (LFD121)](https://training.linuxfoundation.org/training/developing-secure-software-lfd121/)** — OpenSSF 🇺🇸 · gratuito, com badge
2. **[Web Security Academy](https://portswigger.net/web-security)** — PortSwigger 🇺🇸
3. **[OWASP Top 10](https://owasp.org/www-project-top-ten/)** 📖 · **[OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/)** 📖

### Automação no pipeline — o núcleo desta trilha

1. **[Secure Guardrails](https://academy.semgrep.dev/courses/secure-guardrails)** — Semgrep Academy 🇺🇸 · certificado
2. **[Semgrep Custom Rules Level 1](https://academy.semgrep.dev/courses/custom-rules)** — Semgrep Academy 🇺🇸
3. **[Incident Response for Software Developers](https://academy.semgrep.dev/courses/Incident-response-for-devs)** — Semgrep Academy 🇺🇸
4. **[Security Headers](https://academy.semgrep.dev/courses/security-headers)** — Semgrep Academy 🇺🇸

### Ferramentas — instale e rode em código real

| Ferramenta | Para quê |
|---|---|
| [Semgrep](https://semgrep.dev/) | SAST — encontrar padrões inseguros no código |
| [CodeQL](https://codeql.github.com/docs/) | SAST por consulta — tratar código como banco de dados |
| [Trivy](https://trivy.dev/docs) | SCA + IaC — dependências, imagens, Terraform |
| [OWASP Dependency-Check](https://owasp.org/www-project-dependency-check/) | SCA clássico, muito usado em empresa |
| [OWASP ZAP](https://www.zaproxy.org/) | DAST — varredura dinâmica em aplicação rodando |
| [OWASP Threat Dragon](https://owasp.org/www-project-threat-dragon/) | Threat modeling |

### APIs e containers

- **[API Security in the World of DevSecOps](https://www.apisecuniversity.com/courses/api-security-devsecops)** — APIsec 🇺🇸
- **[Introduction to Kubernetes (LFS158)](https://training.linuxfoundation.org/training/introduction-to-kubernetes/)** — Linux Foundation 🇺🇸
- **[OWASP Kubernetes Top 10](https://owasp.org/www-project-kubernetes-top-ten/)** 📖

---

## 🧪 Laboratórios

| Lab | O que treinar |
|---|---|
| **Seu próprio repositório** | O laboratório principal: pipeline real, código real, falso positivo real |
| [Secure Code Game](https://github.com/skills/secure-code-game) | Code review seguro, inclusive LLM e Agentic AI |
| [Kubernetes Goat](https://madhuakula.com/kubernetes-goat/) | Cluster vulnerável, isolado |
| [OWASP Juice Shop](https://owasp.org/www-project-juice-shop/) | Alvo para o seu DAST |

### 🛑 Pare de fazer curso aqui

> **Depois da trilha de AppSec: pare de assistir aula sobre ferramenta.**
> Instale [Semgrep](https://semgrep.dev/) e [Trivy](https://trivy.dev/docs) num
> repositório seu e **quebre o build de propósito**. Depois passe uma semana
> triando os achados e escrevendo por que cada falso positivo é falso.
>
> Essa semana de triagem ensina mais que qualquer curso de DevSecOps — e é
> literalmente o trabalho.

---

## 🛠️ Projeto obrigatório

**Um pipeline de segurança que você calibrou.**

1. Pegue um projeto seu (ou o da [trilha de AppSec](appsec.md#-projeto-obrigatório)).
2. **GitHub Actions** rodando [Semgrep](https://semgrep.dev/) + [Trivy](https://trivy.dev/docs) a cada push, falhando o build em severidade alta.
3. **Escreva uma regra customizada** de Semgrep para um padrão inseguro específico do seu código.
4. **Triagem documentada**: liste 10 achados, classifique cada um em verdadeiro/falso positivo e justifique.
5. **Threat model** do projeto no [Threat Dragon](https://owasp.org/www-project-threat-dragon/).
6. **Um documento de guardrails**: o que o time pode fazer, o que quebra o build, e como pedir exceção.

O item 6 é o que separa DevSecOps de "instalei um scanner".

---

## 🟧 Should — depois do projeto, não antes

- **[OWASP SAMM Fundamentals](https://owaspsamm.thinkific.com/courses/samm)** — maturidade de programa, agora sim é a hora
- **[OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/)** 📖 — requisitos como contrato com o time
- **IaC e política como código** — [Trivy](https://trivy.dev/docs) em Terraform
- **[Cloud Security](cloud-security.md)** — o pipeline entrega em algum lugar
- **Detecção em produção** — [Sigma](https://github.com/SigmaHQ/sigma)

---

## 🔬 Deep dive

**Não é caminho crítico.**

- 🟨 **[AI & LLM Security](ai-security.md)** — cadeia de suprimentos de modelo, agentes
- 🟨 **[Fundamentals of Cybersecurity Architecture](https://app.cybrary.it/browse/course/fundamentals-of-cybersecurity-architecture)** — Cybrary 🇺🇸 *(gratuidade a validar)*
- 🟨 **[DevSecOps](https://app.cybrary.it/browse/course/devsecops)** — Cybrary 🇺🇸 *(gratuidade a validar)*
- ⬜ **Kubernetes a fundo** — admission control, política, runtime

---

## 📈 Próximo nível profissional

```text
DevSecOps  ──┬──►  Security Engineer / Platform Security  (guardrails, plataforma)
             ├──►  Security Architect                     (desenho, múltiplos domínios)
             ├──►  Product Security                       (produto ponta a ponta)
             └──►  AppSec Manager / líder de programa      (SAMM, métricas)
```

---

## ✅ Checkpoint

**Você está pronto para se candidatar quando…**

- [ ] Tenho um pipeline que roda SAST e SCA e **quebra o build** — e sei justificar o limiar
- [ ] Escrevi uma regra customizada de SAST para um padrão do meu próprio código
- [ ] Triei 10 achados e defendi, por escrito, cada classificação
- [ ] Fiz um threat model completo e derivei requisitos dele
- [ ] Explico a diferença entre SAST, DAST, SCA e IaC scanning — e quando cada um falha
- [ ] Escrevi um documento de guardrails que um time consegue seguir
- [ ] Explico um ataque de cadeia de suprimentos e o que no meu pipeline o detectaria
- [ ] Consigo dizer "não vamos bloquear isso agora" e sustentar o porquê
