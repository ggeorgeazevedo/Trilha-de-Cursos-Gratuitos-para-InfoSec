<div align="center">

# 🛡️ Trilha de Cursos Gratuitos para InfoSec

**A maior e melhor curadoria de cursos _gratuitos_ de Segurança da Informação — do zero ao especialista.**

Cada curso listado é **real, gratuito e de fonte oficial**. Nada de pirataria, nada de link quebrado, nada inventado.

![Awesome](https://img.shields.io/badge/awesome-yes-8a2be2?style=flat-square)
![Cursos](https://img.shields.io/badge/cursos-150%2B-3fb950?style=flat-square)
![Idiomas](https://img.shields.io/badge/idiomas-PT_·_EN_·_ES-4b91f1?style=flat-square)
![Licença](https://img.shields.io/badge/licença-CC_BY_4.0-blue?style=flat-square)
![PRs](https://img.shields.io/badge/PRs-bem--vindos-8a63d2?style=flat-square)

![Link Check](https://github.com/ggeorgeazevedo/Trilha-de-Cursos-Gratuitos-para-InfoSec/actions/workflows/link-check.yml/badge.svg)

</div>

---

## 🎯 Objetivo

Reunir num só lugar uma trilha completa para **qualquer pessoa aprender Cyber Security de graça** — dos fundamentos de TI aos tópicos mais avançados como AppSec, Cloud Security, Red/Blue Team, Reverse Engineering e Segurança em IA. A curadoria atende **iniciantes, intermediários, avançados e especialistas**, e é feita para crescer com a comunidade.

> ⚠️ **Princípio de qualidade:** só entram cursos **oficiais, gratuitos, atualizados e mantidos**. Sem pirataria, sem conteúdo pago, sem links quebrados. Os links são verificados automaticamente por CI (veja o badge de _link check_).

---

## 📑 Índice

- [Como usar](#-como-usar) · [Legenda](#-legenda)
- **Base:** [Fundamentos](#-fundamentos) · [Introdução à Segurança](#-introdução-à-segurança-da-informação) · [Programação para Segurança](#-programação-para-segurança)
- **Ofensiva:** [Red Team / Pentest](#-red-team--pentest-web--mobile) · [Bug Bounty](#-bug-bounty) · [Reverse Engineering & Malware](#-reverse-engineering--malware-analysis)
- **Defensiva:** [Blue Team / SOC](#-blue-team--soc-dfir--defesa) · [Purple Team](#-purple-team) · [Incident Response & DFIR](#-incident-response--dfir) · [SIEM / SOAR](#-siem--soar) · [Threat Intelligence](#-threat-intelligence) · [OSINT](#-osint)
- **Dev & Cloud:** [AppSec & DevSecOps](#-appsec-devsecops--api-security) · [GitHub & DevSecOps Tooling](#-github-security--devsecops-tooling) · [Cloud & Containers](#-cloud--container-security) · [Kubernetes & Container Security](#-kubernetes--container-security)
- **Especialidades:** [AI & LLM Security](#-ai--llm-security) · [IAM & Identidade](#-iam--identidade) · [Criptografia](#-criptografia) · [Windows](#-windows) · [GRC & Frameworks](#-grc-governança--frameworks)
- **Prática:** [Labs & CTFs](#-labs-ctfs--hands-on) · [Certificações gratuitas](#-certificações-gratuitas)
- **Idiomas:** [Cursos em Espanhol 🇪🇸](#-cursos-em-espanhol)
- **Extras:** [Roadmaps](#-roadmaps) · [Rankings](#-rankings-da-comunidade) · [Como contribuir](#-como-contribuir) · [Licença](#-licença)

---

## 🚀 Como usar

1. Comece pelos **[Fundamentos](#-fundamentos)** se é iniciante, ou pule direto para a área que te interessa.
2. Siga um dos **[Roadmaps](#-roadmaps)** para ter uma ordem ideal de estudo.
3. Use **Ctrl/Cmd + F** para filtrar por idioma (🇧🇷 🇺🇸 🇪🇸), fornecedor ou tecnologia.
4. Achou um curso ótimo que não está aqui? Veja **[Como contribuir](#-como-contribuir)**.

## 🔤 Legenda

| Campo | Valores |
|---|---|
| **Idioma** | 🇧🇷 Português · 🇺🇸 Inglês · 🇪🇸 Espanhol |
| **Nível** | 🟢 Iniciante · 🟡 Intermediário · 🔴 Avançado |
| **Certificado** | ✅ Sim · ❌ Não · — Varia/Não confirmado |
| **Tipo** | 💯 100% Gratuito · 🎧 Audit (grátis sem cert.) · 🔓 Freemium (parte grátis) |

> Cada linha linka para a página **oficial** do curso. Campos detalhados (carga horária, competências, pré-requisitos, tecnologias) ficam nas fichas em [`courses/`](courses/) e no modelo de [CONTRIBUTING.md](CONTRIBUTING.md), preenchidos conforme a curadoria evolui.

---

## 🧱 Fundamentos

### TI e Sistemas Operacionais

| Curso | Fornecedor | Idioma | Nível | Cert. | Tipo |
|---|---|:--:|:--:|:--:|:--:|
| [Primeiros Passos em Tecnologia](https://www.ev.org.br/trilhas-de-conhecimento/primeiros-passos-em-tecnologia) | Fundação Bradesco | 🇧🇷 | 🟢 | ✅ | 💯 |
| [Fundamentos de TI: Hardware e Software](https://www.ev.org.br/cursos/fundamentos-de-ti-hardware-e-software) | Fundação Bradesco | 🇧🇷 | 🟢 | ✅ | 💯 |
| [Linux Fundamentos](https://www.eucapacito.com.br/curso-ec/linux-fundamentos/) | FIAP / EuCapacito | 🇧🇷 | 🟢 | ✅ | 💯 |
| [Linux 100: Fundamentals](https://academy.tcm-sec.com/p/linux-fundamentals) | TCM Security | 🇺🇸 | 🟢 | ✅ | 💯 |
| [Introduction to Linux (LFS101)](https://training.linuxfoundation.org/training/introduction-to-linux/) | Linux Foundation | 🇺🇸 | 🟢 | ❌ | 💯 |

### Redes

| Curso | Fornecedor | Idioma | Nível | Cert. | Tipo |
|---|---|:--:|:--:|:--:|:--:|
| [Conceitos Básicos de Redes](https://www.netacad.com/pt/courses/networking-basics?courseLang=pt-BR) | Cisco Networking Academy | 🇧🇷 | 🟢 | ✅ | 💯 |
| [Dispositivos de Rede e Configuração Inicial](https://www.netacad.com/pt/courses/networking-devices-and-initial-configuration?courseLang=pt-BR) | Cisco Networking Academy | 🇧🇷 | 🟢 | ✅ | 💯 |
| [Introdução à IoT e à Transformação Digital](https://www.netacad.com/pt/courses/introduction-iot?courseLang=pt-BR) | Cisco Networking Academy | 🇧🇷 | 🟢 | ✅ | 💯 |
| [Network Basics](https://app.cybrary.it/browse/course/network-fundamentals-v2) | Cybrary | 🇺🇸 | 🟢 | — | 🔓 |
| [Fundamentals of Network Security](https://www.paloaltonetworks.com/cyberpedia/free-cybersecurity-education-courses) | Palo Alto Networks | 🇺🇸 | 🟢 | ✅ | 💯 |

### Programação

| Curso | Fornecedor | Idioma | Nível | Cert. | Tipo |
|---|---|:--:|:--:|:--:|:--:|
| [Learn to Program](https://www.eucapacito.com.br/cursos/learn-to-program/) | FIAP / EuCapacito | 🇧🇷 | 🟢 | ✅ | 💯 |
| [Python Básico](https://solyd.com.br/treinamentos/python-basico/) | Solyd Offensive Security | 🇧🇷 | 🟢 | ✅ | 💯 |
| [Fundamentos do Python 1](https://www.netacad.com/pt/courses/python-essentials-1?courseLang=pt-BR) | Cisco Networking Academy | 🇧🇷 | 🟢 | ✅ | 💯 |
| [Linguagem de Programação Python — Básico](https://www.ev.org.br/cursos/linguagem-de-programacao-python-basico) | Fundação Bradesco | 🇧🇷 | 🟢 | ✅ | 💯 |
| [Crie um site com HTML, CSS e JavaScript](https://www.ev.org.br/cursos/crie-um-site-simples-usando-html-css-e-javascript) | Fundação Bradesco | 🇧🇷 | 🟢 | ✅ | 💯 |
| [Aprendendo com Python](https://www.escolavirtual.gov.br/curso/629) | Escola Virtual Gov (ENAP) | 🇧🇷 | 🟢 | ✅ | 💯 |
| [Intro to Python](https://app.cybrary.it/browse/course/python) | Cybrary | 🇺🇸 | 🟢 | — | 🔓 |
| [Primeiros Passos para Desenvolvimento Web](https://web.dio.me/course/primeiros-passos-para-desenvolvimento-web/learning/9a77b82b-03d2-413f-a28b-18ac6c5fa725) | DIO | 🇧🇷 | 🟢 | ✅ | 💯 |
| [CS50: Introduction to Computer Science](https://cs50.harvard.edu/x/) | Harvard University | 🇺🇸 | 🟢 | 🎧 | 🎧 |
| [CC50: Introdução à Ciência da Computação](https://materiais.napratica.org.br/cc50) | Fundação Estudar (CS50 PT) | 🇧🇷 | 🟢 | 🎧 | 🎧 |
| [Programming 100: Fundamentals](https://academy.tcm-sec.com/p/programming-100-fundamentals) | TCM Security | 🇺🇸 | 🟢 | ✅ | 💯 |

### Cloud & Geral

| Curso | Fornecedor | Idioma | Nível | Cert. | Tipo |
|---|---|:--:|:--:|:--:|:--:|
| [Cloud Fundamentals, Administration and Solution Architect](https://www.eucapacito.com.br/cursos/cloud-fundamentals/) | FIAP / EuCapacito | 🇧🇷 | 🟢 | ✅ | 💯 |
| [Primeiros passos com AWS](https://web.dio.me/course/primeiros-passos-com-aws/learning/726666b9-d62e-4957-9cab-2ce3aca2e3fa/) | DIO | 🇧🇷 | 🟢 | ✅ | 💯 |
| [Introdução prática à computação em nuvem usando AWS](https://web.dio.me/course/Introducao-pratica-a-computacao-em-nuvem-usando-AWS/learning/e5310041-3a80-44d5-bd22-ebc4ff548c67/) | DIO | 🇧🇷 | 🟢 | ✅ | 💯 |
| [Practical Help Desk](https://academy.tcm-sec.com/p/practical-help-desk) | TCM Security | 🇺🇸 | 🟢 | ✅ | 💯 |
| [Soft Skills for the Job Market](https://academy.tcm-sec.com/p/soft-skills-for-the-job-market) | TCM Security | 🇺🇸 | 🟢 | ✅ | 💯 |

---

## 🖥️ Windows

| Curso | Fornecedor | Idioma | Nível | Cert. | Tipo |
|---|---|:--:|:--:|:--:|:--:|
| [Windows Security (learning path)](https://ost2.fyi/) | OpenSecurityTraining2 | 🇺🇸 | 🟡 | ❌ | 💯 |
| [Windows Fundamentals](https://letsdefend.io/) | LetsDefend | 🇺🇸 | 🟢 | — | 🔓 |
| [Segurança de Endpoint](https://www.netacad.com/pt/courses/endpoint-security?courseLang=pt-BR) | Cisco Networking Academy | 🇧🇷 | 🟢 | ✅ | 💯 |

---

## 🛡️ Introdução à Segurança da Informação

| Curso | Fornecedor | Idioma | Nível | Cert. | Tipo |
|---|---|:--:|:--:|:--:|:--:|
| [Introdução à Cibersegurança](https://www.netacad.com/pt/courses/introduction-to-cybersecurity?courseLang=pt-BR) | Cisco Networking Academy | 🇧🇷 | 🟢 | ✅ | 💯 |
| [Certified in Cybersecurity (CC)](https://www.isc2.org/landing/1MCC) | ISC² | 🇺🇸 | 🟢 | ✅ | 💯 |
| [Practical Security Fundamentals](https://academy.tcm-sec.com/p/practical-security-fundamentals) | TCM Security | 🇺🇸 | 🟢 | ✅ | 💯 |
| [Segurança em Tecnologia da Informação](https://www.ev.org.br/cursos/seguranca-em-tecnologia-da-informacao) | Fundação Bradesco | 🇧🇷 | 🟢 | ✅ | 💯 |
| [CyberSecurity](https://www.eucapacito.com.br/cursos/cybersecurity/) | FIAP / EuCapacito | 🇧🇷 | 🟢 | ✅ | 💯 |
| [Segurança da Informação para Todos](https://www.escolavirtual.gov.br/curso/1256) | Escola Virtual Gov (ENAP) | 🇧🇷 | 🟢 | ✅ | 💯 |
| [Fundamentos de Segurança da Informação na Transformação Digital](https://www.escolavirtual.gov.br/curso/916) | Escola Virtual Gov (ENAP) | 🇧🇷 | 🟢 | ✅ | 💯 |
| [Fortinet Certified Fundamentals (FCF) Cybersecurity](https://training.fortinet.com/local/staticpage/view.php?page=fcf_cybersecurity) | Fortinet | 🇺🇸 | 🟢 | ✅ | 💯 |
| [Fortinet Certified Associate (FCA) Cybersecurity](https://training.fortinet.com/local/staticpage/view.php?page=fca_cybersecurity) | Fortinet | 🇺🇸 | 🟡 | ✅ | 💯 |
| [Entry-Level Cybersecurity Training](https://app.cybrary.it/browse/course/entry-level-cybersecurity-training) | Cybrary | 🇺🇸 | 🟢 | — | 🔓 |
| [Cyber Security 101 (learning path)](https://tryhackme.com/path/outline/introtocyber) | TryHackMe | 🇺🇸 | 🟢 | — | 🔓 |

---

## 🐍 Programação para Segurança

| Curso | Fornecedor | Idioma | Nível | Cert. | Tipo |
|---|---|:--:|:--:|:--:|:--:|
| [PowerShell for Security Professionals](https://app.cybrary.it/browse/course/powershell-for-security-professionals) | Cybrary | 🇺🇸 | 🟡 | — | 🔓 |
| [Python for Cybersecurity Professionals](https://app.cybrary.it/browse/course/python-for-cybersecurity-professionals) | Cybrary | 🇺🇸 | 🟡 | — | 🔓 |

---

## 🔴 Red Team — Pentest, Web & Mobile

| Curso | Fornecedor | Idioma | Nível | Cert. | Tipo |
|---|---|:--:|:--:|:--:|:--:|
| [Web Security Academy](https://portswigger.net/web-security) | PortSwigger | 🇺🇸 | 🟡 | ❌ | 💯 |
| [Introdução ao Hacking e Pentest 2.0](https://solyd.com.br/treinamentos/introducao-ao-hacking-e-pentest-2/) | Solyd Offensive Security | 🇧🇷 | 🟢 | ✅ | 💯 |
| [Introdução ao Pentest na Prática](https://desecsecurity.com/curso/introducao-pentest) | Desec Security | 🇧🇷 | 🟢 | ✅ | 💯 |
| [Getting Started in API Pen-Testing](https://www.apisecuniversity.com/courses/) | APIsec University | 🇺🇸 | 🟡 | ✅ | 💯 |
| [API Penetration Testing](https://www.apisecuniversity.com/courses/api-penetration-testing) | APIsec University | 🇺🇸 | 🟡 | ✅ | 💯 |
| [Free Android Application Security / Pentest](https://www.mobilehackinglab.com/course/free-android-application-security-course) | Mobile Hacking Lab | 🇺🇸 | 🟡 | — | 💯 |
| [Free iOS Application Security / Pentest](https://www.mobilehackinglab.com/course/free-ios-application-security-course) | Mobile Hacking Lab | 🇺🇸 | 🟡 | — | 💯 |
| [Android Frida Labs](https://www.mobilehackinglab.com/course/android-frida-labs) | Mobile Hacking Lab | 🇺🇸 | 🔴 | — | 💯 |
| [Offensive Security Operations](https://app.cybrary.it/browse/course/offensive-security-operations) | Cybrary | 🇺🇸 | 🟡 | — | 🔓 |
| [Mapa de cursos Android (Pentest Mobile)](https://app.hextree.io/map/android) | Hextree.io | 🇺🇸 | 🟡 | — | 🔓 |
| [Offensive Android Programming](https://www.mobilehackinglab.com/course/offensive-android-programming) | Mobile Hacking Lab | 🇺🇸 | 🔴 | — | 💯 |
| [Offensive iOS Programming](https://www.mobilehackinglab.com/course/offensive-ios-programming) | Mobile Hacking Lab | 🇺🇸 | 🔴 | — | 💯 |

---

## 🎯 Bug Bounty

| Curso | Fornecedor | Idioma | Nível | Cert. | Tipo |
|---|---|:--:|:--:|:--:|:--:|
| [Hacker101](https://www.hacker101.com/) | HackerOne | 🇺🇸 | 🟢 | ❌ | 💯 |
| [Bug Hunter University](https://bughunters.google.com/learn) | Google | 🇺🇸 | 🟡 | ❌ | 💯 |
| [Web Security Academy](https://portswigger.net/web-security) | PortSwigger | 🇺🇸 | 🟡 | ❌ | 💯 |

---

## 🧬 Reverse Engineering & Malware Analysis

| Curso | Fornecedor | Idioma | Nível | Cert. | Tipo |
|---|---|:--:|:--:|:--:|:--:|
| [Reverse Engineering & Malware Analysis (learning paths)](https://ost2.fyi/) | OpenSecurityTraining2 | 🇺🇸 | 🟡 | ❌ | 💯 |
| [Reverse Engineering 101](https://malwareunicorn.org/workshops/re101.html) | Malware Unicorn | 🇺🇸 | 🟡 | ❌ | 💯 |
| [Reverse Engineering 102](https://malwareunicorn.org/workshops/re102.html) | Malware Unicorn | 🇺🇸 | 🔴 | ❌ | 💯 |

---

## 🔵 Blue Team — SOC, DFIR & Defesa

| Curso | Fornecedor | Idioma | Nível | Cert. | Tipo |
|---|---|:--:|:--:|:--:|:--:|
| [Fundamentals of SOC](https://www.paloaltonetworks.com/cyberpedia/free-cybersecurity-education-courses) | Palo Alto Networks | 🇺🇸 | 🟢 | ✅ | 💯 |
| [Blue Team Junior Analyst Pathway](https://www.securityblue.team/courses/blue-team-junior-analyst-pathway-bundle) | Security Blue Team | 🇺🇸 | 🟢 | ✅ | 🔓 |
| [Defensive Security Operations](https://app.cybrary.it/browse/course/defensive-security-operations) | Cybrary | 🇺🇸 | 🟡 | — | 🔓 |
| [Defensive Security and Cyber Risk](https://app.cybrary.it/browse/course/defensive-security-and-cyber-risk) | Cybrary | 🇺🇸 | 🟡 | — | 🔓 |
| [ICS Cybersecurity (ICS300)](https://ics-training.inl.gov/learn/courses/352/industrial-control-system-cybersecurity-ics300-training) | Idaho National Laboratory (INL) | 🇺🇸 | 🔴 | ✅ | 💯 |

---

## 🚨 Incident Response & DFIR

| Curso | Fornecedor | Idioma | Nível | Cert. | Tipo |
|---|---|:--:|:--:|:--:|:--:|
| [SOC Fundamentals / Phishing Email Analysis](https://letsdefend.io/) | LetsDefend | 🇺🇸 | 🟢 | — | 🔓 |
| [Digital Forensics Basics](https://app.cybrary.it/browse/course/digital-forensics-basics) | Cybrary | 🇺🇸 | 🟢 | — | 🔓 |

---

## 🟣 Purple Team

| Curso | Fornecedor | Idioma | Nível | Cert. | Tipo |
|---|---|:--:|:--:|:--:|:--:|
| [Foundations of Purple Teaming](https://www.academy.attackiq.com/courses/foundations-of-purple-teaming) | AttackIQ Academy | 🇺🇸 | 🟡 | ✅ | 💯 |
| [Foundations of Breach & Attack Simulation](https://www.academy.attackiq.com/courses/foundations-of-breach-attack-simulation) | AttackIQ Academy | 🇺🇸 | 🟡 | ✅ | 💯 |
| [Foundations of Operationalizing MITRE ATT&CK v13](https://www.academy.attackiq.com/courses/foundations-of-operationalizing-mitre-attck-v13) | AttackIQ Academy | 🇺🇸 | 🟡 | ✅ | 💯 |

---

## 🧠 Threat Intelligence

| Recurso | Fornecedor | Idioma | Nível | Cert. | Tipo |
|---|---|:--:|:--:|:--:|:--:|
| [MITRE ATT&CK](https://attack.mitre.org/) | MITRE | 🇺🇸 | 🟡 | ❌ | 💯 |
| [Foundations of Operationalizing MITRE ATT&CK](https://www.academy.attackiq.com/courses/foundations-of-operationalizing-mitre-attck-v13) | AttackIQ Academy | 🇺🇸 | 🟡 | ✅ | 💯 |

---

## 🕵️ OSINT

| Recurso | Fornecedor | Idioma | Nível | Cert. | Tipo |
|---|---|:--:|:--:|:--:|:--:|
| [OSINT Framework](https://osintframework.com/) | OSINT Framework | 🇺🇸 | 🟢 | ❌ | 💯 |
| [OSINT rooms](https://tryhackme.com/) | TryHackMe | 🇺🇸 | 🟢 | — | 🔓 |

---

## 🧩 AppSec, DevSecOps & API Security

| Curso | Fornecedor | Idioma | Nível | Cert. | Tipo |
|---|---|:--:|:--:|:--:|:--:|
| [OWASP Top 10](https://owasp.org/www-project-top-ten/) | OWASP | 🇺🇸 | 🟢 | ❌ | 💯 |
| [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/) | OWASP | 🇺🇸 | 🟡 | ❌ | 💯 |
| [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/) | OWASP | 🇺🇸 | 🔴 | ❌ | 💯 |
| [OWASP SAMM Fundamentals](https://owaspsamm.thinkific.com/courses/samm) | OWASP | 🇺🇸 | 🟡 | ✅ | 💯 |
| [Developing Secure Software (LFD121)](https://openssf.org/training/courses/) | OpenSSF / Linux Foundation | 🇺🇸 | 🟡 | ✅ | 💯 |
| [OWASP Top 10 — 2021](https://app.cybrary.it/browse/course/owasp) | Cybrary | 🇺🇸 | 🟢 | — | 🔓 |
| [DevSecOps](https://app.cybrary.it/browse/course/devsecops) | Cybrary | 🇺🇸 | 🟡 | — | 🔓 |
| [Fundamentals of Cybersecurity Architecture](https://app.cybrary.it/browse/course/fundamentals-of-cybersecurity-architecture) | Cybrary | 🇺🇸 | 🟡 | — | 🔓 |
| [API Security Fundamentals](https://www.apisecuniversity.com/courses/api-security-fundamentals) | APIsec University | 🇺🇸 | 🟢 | ✅ | 💯 |
| [OWASP API Security Top 10 and Beyond!](https://www.apisecuniversity.com/courses/owasp-api-security-top-10-and-beyond) | APIsec University | 🇺🇸 | 🟡 | ✅ | 💯 |
| [Securing API Servers](https://www.apisecuniversity.com/courses/securing-api-servers) | APIsec University | 🇺🇸 | 🟡 | ✅ | 💯 |
| [API Security in the World of DevSecOps](https://www.apisecuniversity.com/courses/api-security-devsecops) | APIsec University | 🇺🇸 | 🟡 | ✅ | 💯 |
| [API Authentication Best Practices](https://www.apisecuniversity.com/courses/api-authentication) | APIsec University | 🇺🇸 | 🟡 | ✅ | 💯 |
| [Start Left: API SecDevOps](https://www.apisecuniversity.com/courses/start-left-api-secdevops) | APIsec University | 🇺🇸 | 🟡 | ✅ | 💯 |

---

## 🐙 GitHub Security & DevSecOps Tooling

| Curso | Fornecedor | Idioma | Nível | Cert. | Tipo |
|---|---|:--:|:--:|:--:|:--:|
| [Secure Code Game](https://github.com/skills/secure-code-game) | GitHub | 🇺🇸 | 🟡 | ❌ | 💯 |
| [GitHub Skills](https://skills.github.com/) | GitHub | 🇺🇸 | 🟢 | ❌ | 💯 |

> O _Secure Code Game_ inclui temporadas de **LLM Security** e **Agentic AI** — ótimo para praticar code review seguro no navegador.

---

## ☁️ Cloud & Container Security

| Curso | Fornecedor | Idioma | Nível | Cert. | Tipo |
|---|---|:--:|:--:|:--:|:--:|
| [Fundamentals of Cloud Security](https://www.paloaltonetworks.com/cyberpedia/free-cybersecurity-education-courses) | Palo Alto Networks | 🇺🇸 | 🟢 | ✅ | 💯 |
| [Microsoft Learn — Segurança (Azure)](https://learn.microsoft.com/training/browse/?products=azure&subjects=security) | Microsoft Learn | 🇺🇸 | 🟢 | 🎧 | 💯 |
| [Google Cloud Skills Boost](https://www.cloudskillsboost.google/) | Google Cloud | 🇺🇸 | 🟢 | 🔓 | 🔓 |
| [AWS Skill Builder](https://skillbuilder.aws/) | AWS | 🇺🇸 | 🟢 | 🔓 | 🔓 |

## ☸️ Kubernetes & Container Security

| Curso | Fornecedor | Idioma | Nível | Cert. | Tipo |
|---|---|:--:|:--:|:--:|:--:|
| [Introduction to Kubernetes (LFS158)](https://training.linuxfoundation.org/training/introduction-to-kubernetes/) | Linux Foundation | 🇺🇸 | 🟢 | ❌ | 💯 |
| [OWASP Kubernetes Top 10](https://owasp.org/www-project-kubernetes-top-ten/) | OWASP | 🇺🇸 | 🟡 | ❌ | 💯 |

---

## 🤖 AI & LLM Security

| Curso | Fornecedor | Idioma | Nível | Cert. | Tipo |
|---|---|:--:|:--:|:--:|:--:|
| [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/) | OWASP GenAI | 🇺🇸 | 🟡 | ❌ | 💯 |
| [Secure Code Game — LLM & Agentic AI](https://github.com/skills/secure-code-game) | GitHub | 🇺🇸 | 🟡 | ❌ | 💯 |
| [Building Security into AI](https://www.apisecuniversity.com/courses/building-security-into-ai) | APIsec University | 🇺🇸 | 🟡 | ✅ | 💯 |
| [Securing LLM & NLP APIs](https://www.apisecuniversity.com/courses/securing-llm-nlp-apis) | APIsec University | 🇺🇸 | 🟡 | ✅ | 💯 |
| [MCP Security Fundamentals](https://www.apisecuniversity.com/courses/mcp-security-fundamentals) | APIsec University | 🇺🇸 | 🟡 | ✅ | 💯 |
| [AI 100: Fundamentals](https://academy.tcm-sec.com/p/ai-100-fundamentals) | TCM Security | 🇺🇸 | 🟢 | ✅ | 💯 |

---

## 🔑 IAM & Identidade

| Curso | Fornecedor | Idioma | Nível | Cert. | Tipo |
|---|---|:--:|:--:|:--:|:--:|
| [Security, Compliance, and Identity Fundamentals (SC-900)](https://learn.microsoft.com/credentials/certifications/security-compliance-and-identity-fundamentals/) | Microsoft Learn | 🇺🇸 | 🟢 | 🎧 | 💯 |
| [OAuth 2.0 Simplified](https://www.oauth.com/) | Aaron Parecki / Okta | 🇺🇸 | 🟡 | ❌ | 💯 |

---

## 🔐 Criptografia

| Recurso | Fornecedor | Idioma | Nível | Cert. | Tipo |
|---|---|:--:|:--:|:--:|:--:|
| [CryptoHack](https://cryptohack.org/) | CryptoHack | 🇺🇸 | 🟡 | ❌ | 💯 |
| [Crypto 101](https://www.crypto101.io/) | Crypto 101 | 🇺🇸 | 🟢 | ❌ | 💯 |

---

## 📊 SIEM / SOAR

| Curso | Fornecedor | Idioma | Nível | Cert. | Tipo |
|---|---|:--:|:--:|:--:|:--:|
| [Splunk Free Courses (incl. Enterprise Security & SOAR)](https://www.splunk.com/en_us/training/free-courses/overview.html) | Splunk | 🇺🇸 | 🟢 | — | 💯 |

---

## 📋 GRC, Governança & Frameworks

| Curso | Fornecedor | Idioma | Nível | Cert. | Tipo |
|---|---|:--:|:--:|:--:|:--:|
| [Governance Basics](https://app.cybrary.it/browse/course/governance-basics) | Cybrary | 🇺🇸 | 🟢 | — | 🔓 |
| [Compliance Basics](https://app.cybrary.it/browse/course/compliance-basics) | Cybrary | 🇺🇸 | 🟢 | — | 🔓 |
| [Fundamentos da Lei Geral de Proteção de Dados (LGPD)](https://www.escolavirtual.gov.br/curso/603) | Escola Virtual Gov (ENAP) | 🇧🇷 | 🟢 | ✅ | 💯 |
| [Atuação do Encarregado na LGPD](https://www.escolavirtual.gov.br/curso/1041) | Escola Virtual Gov (ENAP) | 🇧🇷 | 🟡 | ✅ | 💯 |
| [Como implementar a LGPD](https://www.escolavirtual.gov.br/curso/529) | Escola Virtual Gov (ENAP) | 🇧🇷 | 🟡 | ✅ | 💯 |
| [Introdução ao CIS Controls](https://www.escolavirtual.gov.br/curso/1153) | Escola Virtual Gov (ENAP) | 🇧🇷 | 🟢 | ✅ | 💯 |
| [CIS Controls 1 a 6](https://www.escolavirtual.gov.br/curso/1073) | Escola Virtual Gov (ENAP) | 🇧🇷 | 🟡 | ✅ | 💯 |
| [CIS Controls 7 a 12](https://www.escolavirtual.gov.br/curso/1132) | Escola Virtual Gov (ENAP) | 🇧🇷 | 🟡 | ✅ | 💯 |
| [CIS Controls 13 a 18](https://www.escolavirtual.gov.br/curso/1154) | Escola Virtual Gov (ENAP) | 🇧🇷 | 🟡 | ✅ | 💯 |
| [API Security for PCI Compliance](https://www.apisecuniversity.com/courses/api-security-for-pci-compliance) | APIsec University | 🇺🇸 | 🟡 | ✅ | 💯 |

---

## 🧪 Labs, CTFs & Hands-on

| Recurso | Fornecedor | Idioma | Nível | Cert. | Tipo |
|---|---|:--:|:--:|:--:|:--:|
| [Web Security Academy (labs)](https://portswigger.net/web-security/all-labs) | PortSwigger | 🇺🇸 | 🟡 | ❌ | 💯 |
| [OWASP Juice Shop](https://owasp.org/www-project-juice-shop/) | OWASP | 🇺🇸 | 🟡 | ❌ | 💯 |
| [OWASP WebGoat](https://owasp.org/www-project-webgoat/) | OWASP | 🇺🇸 | 🟡 | ❌ | 💯 |
| [Hacker101 CTF](https://ctf.hacker101.com/) | HackerOne | 🇺🇸 | 🟡 | ❌ | 💯 |
| [CryptoHack](https://cryptohack.org/) | CryptoHack | 🇺🇸 | 🟡 | ❌ | 💯 |
| [TryHackMe (free rooms)](https://tryhackme.com/) | TryHackMe | 🇺🇸 | 🟢 | — | 🔓 |
| [Hack The Box Academy (free tier)](https://academy.hackthebox.com/) | Hack The Box | 🇺🇸 | 🟡 | — | 🔓 |
| [LetsDefend (free tier)](https://letsdefend.io/) | LetsDefend | 🇺🇸 | 🟢 | — | 🔓 |

---

## 🎓 Certificações gratuitas

Certificações reconhecidas com **treinamento e/ou exame sem custo**:

| Certificação | Fornecedor | Idioma | O que cobre |
|---|---|:--:|---|
| [Certified in Cybersecurity (CC)](https://www.isc2.org/landing/1MCC) | ISC² | 🇺🇸 | Fundamentos de segurança (treinamento + exame gratuitos pelo programa 1MCC) |
| [Fortinet Certified Fundamentals (FCF)](https://training.fortinet.com/local/staticpage/view.php?page=fcf_cybersecurity) | Fortinet | 🇺🇸 | Fundamentos de cibersegurança e ameaças |
| [Introdução à Cibersegurança (badge)](https://www.netacad.com/pt/courses/introduction-to-cybersecurity?courseLang=pt-BR) | Cisco | 🇧🇷 | Conceitos, ameaças e defesa — emite badge |
| [BTJA — Blue Team Junior Analyst](https://www.securityblue.team/courses/blue-team-junior-analyst-pathway-bundle) | Security Blue Team | 🇺🇸 | Fundamentos de defesa, ~30h, certificado de conclusão |
| [Foundations of Operationalizing MITRE ATT&CK](https://www.academy.attackiq.com/courses/foundations-of-operationalizing-mitre-attck-v13) | AttackIQ | 🇺🇸 | ATT&CK aplicado, com certificado |

---

## 🇪🇸 Cursos em Espanhol

| Curso | Fornecedor | Nível | Cert. | Tipo |
|---|---|:--:|:--:|:--:|
| [Introducción a la Ciberseguridad](https://www.netacad.com/es/courses/introduction-to-cybersecurity?courseLang=es-XL) | Cisco Networking Academy | 🟢 | ✅ | 💯 |
| [Redes: conceptos básicos](https://www.netacad.com/es/courses/networking-basics?courseLang=es-XL) | Cisco Networking Academy | 🟢 | ✅ | 💯 |
| [#AprendeCiberseguridad (cursos, guías y talleres)](https://www.incibe.es/aprendeciberseguridad) | INCIBE (España) | 🟢 | — | 💯 |
| [Python Essentials 1](https://www.netacad.com/es/courses/python-essentials-1?courseLang=es-XL) | Cisco Networking Academy | 🟢 | ✅ | 💯 |

> Muitos recursos globais (OWASP, PortSwigger, CryptoHack, MITRE ATT&CK) têm materiais em espanhol ou são independentes de idioma. Contribuições com mais cursos 🇪🇸 são muito bem-vindas.

---

## 🗺️ Roadmaps

Trilhas com **ordem ideal de estudo**, tempo estimado e quando avançar de nível. Cada roadmap referencia cursos desta lista:

- [🧩 Roadmap AppSec](roadmaps/appsec.md)
- [🔵 Roadmap Blue Team / SOC](roadmaps/blue-team-soc.md)
- [🔴 Roadmap Red Team / Pentest](roadmaps/red-team-pentest.md)
- [☁️ Roadmap Cloud Security](roadmaps/cloud-security.md)
- [⚙️ Roadmap DevSecOps](roadmaps/devsecops.md)
- [🎯 Roadmap Bug Bounty](roadmaps/bug-bounty.md)
- [📋 Roadmap GRC](roadmaps/grc.md)
- [🔑 Roadmap IAM & Identidade](roadmaps/iam.md)
- [🤖 Roadmap AI & LLM Security](roadmaps/ai-security.md)

---

## 🏆 Rankings da comunidade

Destaques amplamente recomendados (curadoria, não patrocínio):

**Top essenciais de AppSec (gratuitos)**
1. [PortSwigger Web Security Academy](https://portswigger.net/web-security)
2. [OWASP Top 10](https://owasp.org/www-project-top-ten/)
3. [Developing Secure Software — OpenSSF LFD121](https://openssf.org/training/courses/)
4. [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/)
5. [Secure Code Game — GitHub](https://github.com/skills/secure-code-game)

**Top para começar do zero**
1. [Introdução à Cibersegurança — Cisco](https://www.netacad.com/pt/courses/introduction-to-cybersecurity?courseLang=pt-BR)
2. [Certified in Cybersecurity (CC) — ISC²](https://www.isc2.org/landing/1MCC)
3. [Cyber Security 101 — TryHackMe](https://tryhackme.com/path/outline/introtocyber)

**Top hands-on (labs)**
1. [PortSwigger Web Security Academy](https://portswigger.net/web-security/all-labs)
2. [Hacker101 CTF](https://ctf.hacker101.com/)
3. [LetsDefend](https://letsdefend.io/) · [OWASP Juice Shop](https://owasp.org/www-project-juice-shop/)

**Top Red Team / RE**
1. [OpenSecurityTraining2](https://ost2.fyi/)
2. [Malware Unicorn — RE101](https://malwareunicorn.org/workshops/re101.html)
3. [Hack The Box Academy](https://academy.hackthebox.com/)

---

## 🤝 Como contribuir

Sugestões de cursos são muito bem-vindas! Antes de abrir um PR ou issue, confira os critérios e o modelo de ficha em **[CONTRIBUTING.md](CONTRIBUTING.md)**. Em resumo, só entram cursos **oficiais, gratuitos, atualizados, sem pirataria e sem links quebrados**.

- 💡 Sugerir um curso: abra uma [issue de sugestão](.github/ISSUE_TEMPLATE/sugerir-curso.md).
- 🔧 Adicionar direto: siga o [modelo de PR](.github/PULL_REQUEST_TEMPLATE.md).
- 📇 Fichas detalhadas de cursos ficam em [`courses/`](courses/).

## 📄 Licença

Conteúdo sob **[CC BY 4.0](LICENSE)** — livre para compartilhar e adaptar, com atribuição. Os cursos linkados pertencem aos seus respectivos provedores.

## 🙏 Agradecimentos

À comunidade brasileira e global de Segurança da Informação, e a todos os provedores que disponibilizam educação de qualidade **gratuitamente**. Este projeto é feito por e para a comunidade.

---

<div align="center">
<sub>Mantido com 💜 pela comunidade. Encontrou um link quebrado ou um curso que virou pago? <a href=".github/ISSUE_TEMPLATE/sugerir-curso.md">Abra uma issue</a>.</sub>
</div>
