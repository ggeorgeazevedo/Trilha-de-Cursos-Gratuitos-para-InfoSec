# 🔗 Pré-requisitos e profundidade

Duas perguntas que nenhum roadmap costuma responder:

1. **"Eu posso entrar nesta área agora?"** → a [matriz de pré-requisitos](#matriz-de-pré-requisitos)
2. **"Até onde eu preciso estudar isso?"** → a [tabela de profundidade](#até-onde-estudar-cada-coisa)

---

## Como ler o peso

Peso **não é propriedade do curso** — é propriedade da relação **curso × carreira**.
A [Web Security Academy](CATALOG.md#-pentest-e-red-team) é obrigatória para
AppSec, dispensável para SOC e irrelevante para GRC. Por isso o peso mora nas
trilhas, e não no catálogo.

| | Significa | Regra |
|:--:|---|---|
| 🟥 **Must** | Sem isso você não consegue executar a função | **Máximo 6 por trilha.** Se não cabe em 6, a trilha não está definida |
| 🟧 **Should** | Dá para começar sem, mas você bate no teto em ~6 meses | Máximo 6 |
| 🟨 **Nice** | Melhora, não bloqueia | Fora do caminho crítico |
| ⬜ **Specialist** | **Só se você já escolheu este sub-nicho.** Explicitamente: *não faça agora* | — |

---

## Matriz de pré-requisitos

| Área | 🟥 Must **antes** de entrar | 🟧 Should (primeiros 6 meses) | 🟨 Nice | Nível real de entrada | Do zero | Paralelo? |
|---|---|---|---|:--:|:--:|:--:|
| **[SOC L1](paths/soc.md)** | Redes · **Windows + AD** · vocabulário de segurança · leitura de log | Linux (usar) · SIEM · ATT&CK · phishing | Python · nuvem | 🟢 **Iniciante** | 8–10 m | Sim |
| **[GRC](paths/grc.md)** | Vocabulário de segurança · **conceito de risco** · escrita formal | CIS · NIST CSF · ISO 27001 · LGPD · noção de arquitetura de TI | Auditoria · nuvem | 🟢 **Iniciante** | 6–8 m | Sim |
| **[Threat Intelligence](paths/threat-intel.md)** | Vocabulário de segurança · **OSINT** · **escrita analítica** · redes básicas | ATT&CK · IOC/IOA · TLP · noção de malware | Idiomas · programação | 🟢🟡 Inic./Interm. | ~8 m | Sim |
| **[Pentest](paths/pentest.md)** | Redes · **Linux (operar)** · **HTTP** · segurança | **Active Directory** · scripting · metodologia · relatório | Nuvem · mobile | 🟡 Intermediário | 12–15 m | Sim, após a base |
| **[AppSec](paths/appsec.md)** | **Programar de verdade** · **HTTP/web** · **SQL** · Git · segurança | SDLC · threat modeling · SAST/SCA · APIs · cripto aplicada | Nuvem · containers | 🟡🔴 Interm.-alto | **15–18 m** | Não, do zero |
| **[Cloud Security](paths/cloud-security.md)** | Redes · Linux · **UM provedor (não três)** · **IAM** | IaC · containers · CSPM · logging em nuvem | Kubernetes · multi-cloud | 🟡 Intermediário | 10–12 m | Sim, vindo de infra |
| **[DevSecOps](paths/devsecops.md)** | **Programar** · **Linux (operar)** · **Git + CI/CD** · AppSec | Containers · IaC · nuvem · SAST/DAST/SCA | Kubernetes · policy as code | 🔴 **Avançado** | **18–24 m** | **Não** — é 2ª vaga |
| **[IAM](paths/iam.md)** | **Autenticação × autorização** · **diretórios (AD/Entra)** · noção de app | **OAuth2/OIDC/SAML** · ciclo de vida de identidade · MFA/SSO · PAM | Redes · nuvem | 🟡 Intermediário | 8–10 m | Sim |
| **[DFIR — 1ª linha](paths/dfir.md)** | **Sistemas (Win + Linux)** · redes · log · SOC | Timeline · aquisição · cadeia de custódia | Memória · malware | 🟡 Intermediário | 10–12 m | Sim, via SOC |
| **[DFIR — forense a fundo](paths/dfir.md)** | Tudo acima + **sistemas de arquivos** · **memória** · **internals** | Volatility · Autopsy · antiforense · jurídico | Reverse engineering | 🔴 Avançado | 18 m+ | Não |
| **[Malware — triagem](paths/malware-re.md)** | Sistemas · redes · **VM/sandbox** · análise comportamental | IOC · YARA · empacotadores | Assembly | 🟡🔴 Interm.-avançado | 15 m+ | Não |
| **[Reverse Engineering](paths/malware-re.md)** | **Internals de SO** · **C** · **Assembly** · depuração | Ghidra/IDA · antianálise · exploração | Kernel | 🔴 Avançado | 24 m+ | **Não** |
| **[AI / LLM Security](paths/ai-security.md)** | **AppSec** (o pré-requisito real) · APIs · noção de LLM | RAG · agentes · MCP · avaliação de modelo | Machine learning | 🟡🔴 Interm.-avançado | AppSec + 3 m | Não |
| **[Bug Bounty](paths/bug-bounty.md)** | **HTTP** · **web** · Linux · metodologia | Relatório · APIs · recon · nicho próprio | Mobile · nuvem | 🟡 Intermediário | 12–15 m | Sim, com pentest |

### Três leituras não óbvias desta tabela

**SOC é 🟢 Iniciante, não Intermediário.** É a vaga de entrada mais comum do
mercado, e chamar de "intermediária" espanta exatamente quem tem o perfil dela.
O que ela exige de verdade é **Windows e Active Directory** — não Linux avançado
e não programação.

**DevSecOps tem a barra mais alta de todas as trilhas "normais".** Ela pede
AppSec *inteira* como pré-requisito, mais infraestrutura. É uma excelente
segunda vaga e uma péssima primeira.

**GRC é a única rota em que base técnica profunda é opcional** — e é por isso
que é a transição mais rápida para quem vem de auditoria, direito ou processos.
O preço: sem noção de arquitetura de TI, a carreira estaciona por volta do ano 2.

---

## Até onde estudar cada coisa

Cinco degraus. A pergunta *"preciso saber Linux?"* está mal formulada — a
pergunta certa é *"preciso saber Linux **até que degrau**?"*.

| Degrau | Nome | Significa |
|:--:|---|---|
| **1** | **Conhecer** | Sei o vocabulário e reconheço quando alguém fala disso |
| **2** | **Usar** | Executo tarefas do dia a dia sem tutorial |
| **3** | **Operar** | Configuro, administro e resolvo quando quebra |
| **4** | **Endurecer** | Configuro com segurança, sei o que monitorar e o que detectar |
| **5** | **Quebrar / Internals** | Sei explorar e sei o que a documentação não conta |

### Tabela de corte por carreira

> Leia assim: *"Para SOC, preciso de Linux no degrau 2 (usar) — **não** preciso administrar servidor Linux."*

| Tecnologia | SOC | Pentest | AppSec | DevSecOps | CloudSec | DFIR | GRC | CTI |
|---|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
| **Redes / TCP-IP** | **3** | **4** | 2 | 2 | 3 | **4** | 1 | 2 |
| **Linux** | 2 | **3** | 2 | **4** | 3 | **4** | 1 | 1 |
| **Windows + AD** | **4** | **4** | 1 | 2 | 2 | **5** | 1 | 2 |
| **HTTP / Web** | 3 | **5** | **5** | 4 | 3 | 3 | 1 | 2 |
| **Python / script** | 2 | 3 | 3 | **4** | 3 | 3 | 1 | 2 |
| **SQL / banco** | 1 | 3 | **4** | 2 | 2 | 3 | 1 | 1 |
| **Git** | 1 | 2 | 3 | **5** | 3 | 1 | 1 | 1 |
| **CI/CD** | 1 | 1 | 3 | **5** | 3 | 1 | 1 | 1 |
| **Nuvem** | 2 | 2 | 2 | 4 | **5** | 3 | 2 | 1 |
| **Containers / K8s** | 1 | 2 | 2 | **4** | **4** | 2 | 1 | 1 |
| **APIs** | 2 | **4** | **5** | 4 | 3 | 2 | 1 | 1 |
| **IAM / identidade** | 2 | 3 | 3 | 3 | **5** | 2 | 3 | 1 |
| **Criptografia** | 1 | 2 | 3 | 2 | 3 | 2 | 2 | 1 |
| **Log / SIEM** | **5** | 1 | 1 | 2 | 3 | **4** | 2 | 3 |
| **AppSec / OWASP** | 1 | **4** | **5** | **5** | 3 | 2 | 2 | 1 |
| **MITRE ATT&CK** | **4** | 3 | 1 | 1 | 2 | **4** | 2 | **5** |
| **Risco / normas** | 1 | 1 | 2 | 2 | 2 | 2 | **5** | 2 |

**Os números baixos são a parte importante desta tabela.** Um candidato a SOC
olha a linha de CI/CD, vê **1**, e sabe que não precisa aprender GitHub Actions
este ano. Um candidato a GRC olha Linux, vê **1**, e para de se sentir fraudulento
por não saber `sed`.

### Exemplo detalhado — Linux

```text
Linux
├── 1 · Conhecer ......... kernel, distro, shell, permissões — o vocabulário
│      └─ suficiente para: GRC, Threat Intelligence
├── 2 · Usar ............. navegar, ler arquivo, pipe, grep, ssh, editar
│      └─ suficiente para: SOC L1, AppSec
├── 3 · Operar ........... serviços, systemd, cron, pacotes, usuários, rede
│      └─ suficiente para: Pentest, Cloud Security
├── 4 · Endurecer ........ hardening CIS, auditd, SELinux, o que logar
│      └─ suficiente para: DevSecOps, DFIR, Security Engineering
└── 5 · Quebrar .......... escalação de privilégio, internals, kernel
       └─ necessário para: Red Team, exploit dev, reverse engineering
```

> Os três cursos de Linux do catálogo cobrem o degrau **1–2**. Nenhum chega em
> *Operar*. Para pentest e DevSecOps, curso não basta: é laboratório e
> administração de máquina de verdade.

### Exemplo detalhado — HTTP e web

```text
HTTP / Web
├── 1 · Conhecer ......... o que é request, response, status code
├── 2 · Usar ............. ler uma requisição no DevTools, entender cookie e sessão
│      └─ suficiente para: GRC, CTI
├── 3 · Operar ........... interceptar em proxy, entender CORS, TLS, redirect
│      └─ suficiente para: SOC, Cloud Security
├── 4 · Endurecer ........ headers de segurança, CSP, cookies seguros, WAF
│      └─ suficiente para: DevSecOps
└── 5 · Quebrar .......... SQLi, XSS, SSRF, IDOR, race condition, request smuggling
       └─ necessário para: AppSec, Pentest web, Bug Bounty
```

---

## Estimativas de tempo — como foram calculadas

Todos os tempos deste repositório são de **meio período (~10–15 h/semana)** e
medem **tempo até estar pronto para se candidatar**, não soma de carga horária
de curso.

São coisas diferentes, e confundi-las é como roadmaps prometem "SOC em 3 meses":
somando as horas dos cursos e ignorando o tempo que a competência leva para
assentar. Em tempo integral, corte pela metade. A 5 h por semana, dobre.

Se um número aqui parecer alto, ele provavelmente está certo. Saber disso agora
evita você desistir no mês 5 achando que o problema é você.
