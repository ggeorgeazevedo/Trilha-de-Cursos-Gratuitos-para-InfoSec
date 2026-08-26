# 🧪 Labs, CTFs e prática

Curso ensina vocabulário. **Laboratório ensina a profissão.**

---

## 🛑 A regra 1:2

> **Para cada hora de curso, duas horas de teclado.**
>
> Se você está há mais de duas semanas sem abrir um terminal, o problema não é
> falta de curso.

A proporção que este repositório recomenda, medida em **tempo**, não em número
de itens:

| | Alvo |
|---|:--:|
| Curso, vídeo, leitura | ~35 % |
| Lab, CTF, exercício | ~40 % |
| Projeto próprio | ~15 % |
| Escrita e documentação | ~10 % |

Os 10 % de escrita são a parte mais subestimada da lista: **um writeup é o único
artefato que um recrutador consegue avaliar sem te entrevistar.**

---

## Onde parar de fazer curso, por trilha

Cada trilha tem um freio explícito marcado 🛑. Em resumo:

| Trilha | O freio |
|---|---|
| [SOC](../paths/soc.md#-pare-de-fazer-curso-aqui) | Depois do BTJA e de um curso de redes: investigue 10 alertas no LetsDefend |
| [Pentest](../paths/pentest.md#-pare-de-fazer-curso-aqui) | Depois de Linux, redes e **um** curso de intro: 10 máquinas no TryHackMe + um relatório |
| [AppSec](../paths/appsec.md#-pare-de-fazer-curso-aqui) | Depois do OWASP Top 10 e dos labs Apprentice: volte ao seu projeto e quebre-o |
| [GRC](../paths/grc.md#-pare-de-fazer-curso-aqui) | Depois do CIS Controls e da LGPD: escreva uma política e um risk register |
| [Cloud](../paths/cloud-security.md#-pare-de-fazer-curso-aqui) | Depois dos fundamentos de **um** provedor: configure errado de propósito e conserte |
| [Threat Intel](../paths/threat-intel.md#-pare-de-fazer-curso-aqui) | Depois do CTI 101: escolha um grupo real e escreva três relatórios |
| [DevSecOps](../paths/devsecops.md#-pare-de-fazer-curso-aqui) | Depois de AppSec: rode Semgrep e Trivy num repositório seu e quebre o build |
| [DFIR](../paths/dfir.md#-pare-de-fazer-curso-aqui) | Depois do BTJA e de Windows: cinco investigações no CyberDefenders |
| [IAM](../paths/iam.md#-pare-de-fazer-curso-aqui) | Depois do OAuth 2.0 Simplified: desenhe um fluxo e quebre-o nos labs |
| [Bug Bounty](../paths/bug-bounty.md#-pare-de-fazer-curso-aqui) | Depois dos labs Practitioner: duas semanas num programa público real |
| [Malware/RE](../paths/malware-re.md#-pare-de-fazer-curso-aqui) | Depois do RE101: cinco amostras na sua VM isolada |
| [AI Security](../paths/ai-security.md#-pare-de-fazer-curso-aqui) | Depois do OWASP Top 10 for LLM: construa um RAG e ataque o seu próprio |

---

## Para começar — nível iniciante

| Lab | Para quê | Custo |
|---|---|---|
| [OverTheWire — Bandit](https://overthewire.org/wargames/bandit/) | **Terminal de verdade.** Comece por aqui, sempre | 💯 |
| [picoCTF](https://picoctf.org/) | A melhor rampa de CTF que existe — Carnegie Mellon | 💯 |
| [Cyber Security 101](https://tryhackme.com/path/outline/introtocyber) | 56 laboratórios guiados no navegador | 🔓 |
| [Learn Git Branching](https://learngitbranching.js.org/) | Git sem medo de quebrar nada | 💯 |

## Web e AppSec

| Lab | Para quê | Custo |
|---|---|---|
| [Web Security Academy — labs](https://portswigger.net/web-security/all-labs) | **O lab mais importante de segurança web que existe** | 💯 |
| [OWASP Juice Shop](https://owasp.org/www-project-juice-shop/) | Aplicação inteira, falhas encadeadas | 💯 |
| [OWASP WebGoat](https://owasp.org/www-project-webgoat/) | Explicação guiada de cada falha | 💯 |
| [Secure Code Game](https://github.com/skills/secure-code-game) | Code review seguro — inclui LLM e Agentic AI | 💯 |
| [Hacker101 CTF](https://ctf.hacker101.com/) | Achar sem roteiro, e ganhar convites privados | 💯 |

## Defesa, SOC e DFIR

| Lab | Para quê | Custo |
|---|---|---|
| [LetsDefend](https://letsdefend.io/) | Triar alerta de verdade, do jeito que chega no plantão | 🔓 |
| [Blue Team Labs Online](https://blueteamlabs.online/) | Desafios com pcap, memória e phishing — para download | 🔓 |
| [CyberDefenders](https://cyberdefenders.org/) | Investigações de DFIR baseadas em incidentes reais | 🔓 |

## Ofensiva

| Lab | Para quê | Custo |
|---|---|---|
| [TryHackMe](https://tryhackme.com/hacktivities) | Salas guiadas, ofensivas e defensivas | 🔓 |
| [Hack The Box Academy](https://academy.hackthebox.com/) | Módulos estruturados | 🔓 |
| [Hack The Box](https://www.hackthebox.com/) | Máquinas sem roteiro | 🔓 |

## Infraestrutura e nuvem

| Lab | Para quê | Custo |
|---|---|---|
| [GOAD — Game of Active Directory](https://github.com/Orange-Cyberdefense/GOAD) | **AD de verdade, vulnerável.** Comece pelo MINILAB (2 VMs) | 💯 |
| [Kubernetes Goat](https://madhuakula.com/kubernetes-goat/) | Cluster vulnerável, ataque e defesa | 💯 |
| **Conta gratuita do seu provedor** | Configure errado, detecte, corrija | 💯 |

## Criptografia

| Lab | Para quê | Custo |
|---|---|---|
| [CryptoHack](https://cryptohack.org/) | Cripto em formato de jogo | 💯 |
| [Cryptopals](https://cryptopals.com/) | Ataques reais a criptografia. Exige programar | 💯 |

---

## ⚠️ Regras de laboratório

1. **Isole.** Máquina virtual, rede separada, snapshot antes. Vale para
   [GOAD](https://github.com/Orange-Cyberdefense/GOAD),
   [Kubernetes Goat](https://madhuakula.com/kubernetes-goat/), amostra de malware
   e qualquer coisa deliberadamente vulnerável. **Nunca exponha na internet.**
2. **Teste só o que você tem permissão de testar.** Programa de bug bounty tem
   escopo publicado; leia antes. Fora do escopo, não é pesquisa — é crime.
3. **Documente enquanto faz.** Depois você não lembra, e o writeup é metade do valor.
4. **Trave e continue.** Empacar faz parte. Trinta minutos travado ensina mais
   que trinta minutos de vídeo — mas duas horas travado no mesmo ponto, não:
   leia a dica e siga.
