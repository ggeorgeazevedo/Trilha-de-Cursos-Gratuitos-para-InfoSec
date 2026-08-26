# 🔵 Trilha — SOC / Blue Team

> **Para quem:** quem quer a vaga de entrada mais comum do mercado de segurança — inclusive quem vem de suporte, helpdesk ou infraestrutura.
> **Primeira vaga realista:** Analista de SOC nível 1
> **Tempo:** do zero **8–10 meses** · de suporte **4–6 meses** · de infra/AD **3–4 meses**
> **É porta de entrada?** **Sim — a melhor que existe.** É a coluna com mais vagas júnior reais.

---

## ⚠️ Antes de começar

**1. Este trabalho é Windows, não Linux.**
A maioria dos roadmaps de SOC começa com três cursos de Linux. A maioria
absoluta dos alertas que você vai triar é **Windows, Active Directory e EDR**.
Você precisa de Linux no degrau *usar* — ler um log, navegar, `grep`. Precisa de
Windows e AD no degrau *endurecer*. Se você inverter essa proporção, vai chegar
na entrevista sabendo `sed` e sem saber o que é um Event ID 4625.

**2. Você não precisa saber programar.**
Não é "programar ajuda muito" — é que **não é requisito da vaga**. Automação com
Python entra no segundo semestre, quando você já está triando alerta. Se alguém
disse que você precisa de Python antes de entrar em SOC, essa pessoa descreveu
a vaga de outra pessoa.

**3. O gargalo não é conhecimento técnico, é escrita.**
Um analista de SOC L1 passa o dia decidindo se um alerta é falso positivo e
**escrevendo por quê**. Ticket mal escrito trava a resposta a incidente inteira.
Essa é a habilidade que separa quem é promovido de quem estaciona — e é a que
nenhum curso ensina. Escreva writeups desde o primeiro mês.

---

## ✅ Pré-requisitos

| Preciso saber | Degrau | Onde consigo |
|---|:--:|---|
| Redes — TCP/IP, DNS, portas, roteamento | 3 · operar | [Base Comum · Trilho B](../FOUNDATIONS.md#trilho-b--redes) |
| **Windows e Active Directory** | 2→4 | [Base Comum · A.3](../FOUNDATIONS.md#a3--windows-e-active-directory--a-parte-que-quase-todo-roadmap-esquece) |
| Vocabulário de segurança — ameaça, vulnerabilidade, controle | 2 · usar | [Base Comum · Trilho C](../FOUNDATIONS.md#trilho-c--vocabulário-de-segurança) |
| Ler log sem se perder | 2 · usar | [Base Comum](../FOUNDATIONS.md) + prática |
| Linux | 2 · usar | [Base Comum · A.1](../FOUNDATIONS.md#a1--linux--escolha-um-não-faça-os-três) |

**Não precisa:** programar · nuvem · Kubernetes · CI/CD · criptografia a fundo ·
pentest · engenharia reversa. Confira os degraus na
[tabela de profundidade](../PREREQUISITES.md#até-onde-estudar-cada-coisa) — a
linha de CI/CD para SOC é **1**.

---

## 🎯 Conhecimentos CORE

| | Conhecimento | Degrau | Como adquirir |
|:--:|---|:--:|---|
| 🟥 | **Windows + Active Directory** — Event IDs, autenticação, GPO | 4 | [Active Directory Domain Services](https://learn.microsoft.com/en-us/training/paths/active-directory-domain-services/) · [Windows Fundamentals](https://app.letsdefend.io/training/lessons/windows-fundamentals) |
| 🟥 | **Triagem de alerta** ponta a ponta | 3 | [Blue Team Junior Analyst (BTJA)](https://www.centri.org/courses/blue-team-junior-analyst-pathway-bundle) · [SOC Fundamentals](https://app.letsdefend.io/training/lessons/soc-fundamentals) |
| 🟥 | **Análise de phishing** — o alerta nº 1 da fila | 3 | [Phishing Email Analysis](https://app.letsdefend.io/training/lessons/phishing-email-analysis) |
| 🟥 | **Log e SIEM** — consultar, correlacionar, concluir | 5 | [Splunk — cursos gratuitos](https://www.splunk.com/en_us/training/free-courses/overview.html) |
| 🟥 | **MITRE ATT&CK** — mapear o que você observou | 4 | [ATT&CK Fundamentals](https://attack.mitre.org/resources/learn-more-about-attack/training/attack-fundamentals/) · [MITRE ATT&CK](https://attack.mitre.org/) |
| 🟥 | **Endpoint e EDR** — o que o agente vê e o que não vê | 3 | [Segurança de Endpoint](https://www.netacad.com/pt/courses/endpoint-security?courseLang=pt-BR) |

---

## 📚 Cursos

### Núcleo da trilha — nesta ordem

1. **[Blue Team Junior Analyst Pathway (BTJA)](https://www.centri.org/courses/blue-team-junior-analyst-pathway-bundle)** — Centri 🇺🇸 · ~30 h · certificado
   Seis cursos: OSINT, Forense Digital, Dark Web, Threat Hunting, Gestão de
   Vulnerabilidades e Análise de Rede. É o melhor ponto de partida gratuito
   para defesa que existe hoje. *(Security Blue Team passou a operar como Centri.)*
2. **[SOC Fundamentals](https://app.letsdefend.io/training/lessons/soc-fundamentals)** e **[Phishing Email Analysis](https://app.letsdefend.io/training/lessons/phishing-email-analysis)** — LetsDefend 🇺🇸
   Se você só puder fazer um curso de SOC, faça o de phishing.
3. **[Segurança de Endpoint](https://www.netacad.com/pt/courses/endpoint-security?courseLang=pt-BR)** — Cisco 🇧🇷 · certificado
4. **[ATT&CK Fundamentals](https://attack.mitre.org/resources/learn-more-about-attack/training/attack-fundamentals/)** — MITRE 🇺🇸
   Treinamento oficial. Depois dele, o [ATT&CK](https://attack.mitre.org/) deixa de ser um cartaz e vira ferramenta.

### SIEM — escolha por onde começar

| Se você… | Faça |
|---|---|
| **quer o SIEM mais pedido em vaga** ⭐ | [Splunk — cursos gratuitos](https://www.splunk.com/en_us/training/free-courses/overview.html) 🇺🇸 · comece por *SOC Essentials: Investigating with Splunk* |
| **quer detecção antes da ferramenta** | [TTP-Based Threat Hunting and Detection Engineering](https://attack.mitre.org/resources/learn-more-about-attack/training/threat-hunting/) — MITRE 🇺🇸 |

### Complementares

- **[Detecting Web Attacks](https://app.letsdefend.io/training/lessons/web-attacks-101)** — LetsDefend 🇺🇸 · reconhecer SQLi e XSS **no log**, que é diferente de explorá-los
- **[Network Fundamentals](https://app.letsdefend.io/training/lessons/network-fundamentals)** — LetsDefend 🇺🇸 · o recorte de redes que o SOC usa
- **[Palo Alto — Free Digital Learning](https://learn.paloaltonetworks.com/learn)** 🇺🇸 · procure *Fundamentals of SOC*, com certificado

> ⚠️ Os cursos da Cybrary que apareciam nesta trilha saíram: desde
> **24/07/2025** só o primeiro curso de cada trilha da Cybrary é gratuito.
> Eles continuam no [catálogo](../CATALOG.md) marcados **`a validar`**, e
> nenhuma trilha deste repositório depende deles.

---

## 🧪 Laboratórios

| Lab | O que treinar | Quando |
|---|---|---|
| [LetsDefend](https://letsdefend.io/) | Triar alerta de verdade, ponta a ponta | Desde o primeiro mês da trilha |
| [Blue Team Labs Online](https://blueteamlabs.online/) | Investigações com pcap, dump de memória, e-mail de phishing | Depois do BTJA |
| [CyberDefenders](https://cyberdefenders.org/) | Desafios de DFIR baseados em incidentes reais | Depois do Checkpoint 2 |
| [Cyber Security 101](https://tryhackme.com/path/outline/introtocyber) | Base hands-on, se ainda não fez | Junto com a Base Comum |
| [GOAD](https://github.com/Orange-Cyberdefense/GOAD) | Ver um ataque de AD acontecer **do lado de dentro** | Quando quiser entender o que gera o alerta |

### 🛑 Pare de fazer curso aqui

> **Depois do BTJA e de um curso de redes: pare.**
> Não faça um quarto curso de introdução. Abra o [LetsDefend](https://letsdefend.io/)
> e investigue **dez alertas de verdade**, documentando cada um.
>
> Nenhum recrutador vai perguntar quantos cursos você fez. Vai perguntar como
> você triou um alerta — e você precisa ter uma resposta com nome, data e
> raciocínio.

---

## 🛠️ Projeto obrigatório

**Um home lab que gera e detecta seus próprios alertas.**

1. Duas VMs que se enxergam — uma Windows (controlador de domínio ou cliente), uma Linux.
2. Centralize os logs das duas em algum lugar (Splunk free, Elastic, ou até `rsyslog` + `grep` — o ponto é a centralização, não a ferramenta).
3. Gere atividade suspeita você mesmo: logon falho em sequência, criação de usuário, execução de binário incomum.
4. **Escreva três detecções suas** e explique por que cada uma dispara e onde ela produziria falso positivo.
5. Investigue **dez alertas** no LetsDefend e escreva o ticket de cada um: o que houve, escopo, evidência, conclusão, próximo passo.
6. Publique tudo num repositório com README explicando as decisões.

Isso é, literalmente, parte do trabalho de um analista de SOC júnior. É a
diferença entre dizer que você sabe e mostrar.

---

## 🟧 Should — depois do projeto, não antes

- **Detection engineering** — [Sigma](https://github.com/SigmaHQ/sigma) e as regras da comunidade
- **Python para automação** — [Fundamentos do Python 1](https://www.netacad.com/pt/courses/python-essentials-1?courseLang=pt-BR) 🇧🇷
- **Threat hunting** — [ATT&CK Based SOC Assessments](https://attack.mitre.org/resources/learn-more-about-attack/training/soc-assessments/)
- **Threat intelligence** — [Cyber Threat Intelligence 101](https://arcx.io/courses/cyber-threat-intelligence-101), gratuito e com certificação
- **Nuvem** — [Introdução a conceitos de segurança, conformidade e identidade](https://learn.microsoft.com/en-us/training/paths/describe-concepts-of-security-compliance-identity/), quando sua empresa tiver nuvem

---

## 🔬 Deep dive

**Não é caminho crítico.** Nada aqui é necessário para a primeira vaga.

- 🟨 **Análise de malware — triagem comportamental**: [Malware Analysis Fundamentals](https://app.letsdefend.io/training/lessons/malware-analysis-fundamentals)
- 🟨 **Purple Team**: [Foundations of Purple Teaming](https://www.academy.attackiq.com/courses/foundations-of-purple-teaming) — só faz sentido dentro de uma empresa com Red e Blue maduros
- ⬜ **Forense a fundo**: [trilha de DFIR](dfir.md)
- ⬜ **OT / ICS**: [ICS300](https://ics-training.inl.gov/learn/courses/352/industrial-control-system-cybersecurity-ics300-training) — nicho industrial avançado, **não** é etapa de carreira em SOC

---

## 📈 Próximo nível profissional

```text
SOC L1  ──►  SOC L2  ──┬──►  Detection Engineer   (Sigma, ATT&CK, dados)
                       ├──►  Analista de IR/DFIR  (forense, timeline)
                       ├──►  Threat Hunter        (hipótese, caça proativa)
                       └──►  Threat Intelligence  (análise, escrita)
```

Para o L2, o que muda: você deixa de responder alerta e passa a **criar
detecção** e a conduzir investigação sem roteiro. As três habilidades pedidas
são regra de detecção, consulta de SIEM avançada e escrita de relatório.

---

## ✅ Checkpoint

**Você está pronto para se candidatar a SOC L1 quando…**

- [ ] Trio um alerta de EDR e escrevo o ticket: o que houve, escopo, evidência, próximo passo
- [ ] Explico o que significam os Event IDs 4624, 4625, 4688 e 4768 — e por que 4768 importa
- [ ] Escrevo uma consulta de SIEM que responde uma pergunta de investigação, não só filtra
- [ ] Mapeio uma técnica observada para o MITRE ATT&CK **e justifico** o mapeamento
- [ ] Distingo falso positivo de verdadeiro positivo com um argumento, não com um palpite
- [ ] Explico como funciona a autenticação Kerberos num domínio Active Directory
- [ ] Analiso um e-mail de phishing: cabeçalho, remetente real, URL, anexo, e digo o que faria
- [ ] Tenho dez investigações documentadas e um home lab que eu mesmo montei

Menos de cinco marcados? Volte para o [LetsDefend](https://letsdefend.io/), não
para a lista de cursos.

---

📌 Achou um recurso gratuito e oficial que deveria estar aqui?
Veja [como contribuir](../CONTRIBUTING.md).
