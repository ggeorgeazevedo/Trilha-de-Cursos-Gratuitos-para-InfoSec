# 🧭 Comece aqui

**Cinco minutos.** No fim você vai saber três coisas: por onde começar, **o que
ignorar**, e quanto tempo isso leva de verdade.

---

## Antes de qualquer coisa — três verdades

**1. Você não precisa fazer todos os cursos deste repositório.**
São 161. A maioria das pessoas que conseguiu a primeira vaga fez entre 8 e 15.
Uma trilha completa de SOC, do zero até estar pronto para se candidatar, usa
**nove recursos** — cerca de 6 % do catálogo. Todo o resto é catálogo, e catálogo
serve para consultar, não para cumprir.

**2. Você não precisa saber programar para trabalhar com segurança.**
Para **SOC**, **GRC** e **Threat Intelligence**, programar é útil e **não é
requisito**. Programação é obrigatória em AppSec, DevSecOps e Reverse
Engineering — três das doze trilhas. Se alguém te disse que você precisa de
Python, C, Assembly, Kubernetes, AWS, Azure, pentest, malware e criptografia
antes de conseguir emprego, essa pessoa somou doze carreiras diferentes.

**3. Ler inglês técnico é requisito real, não opcional.**
Você não precisa falar. Precisa **ler**. Cerca de 70 % do melhor material
gratuito é em inglês, e a partir do segundo ou terceiro mês não há como
contornar. Traduzir a página inteira funciona no começo e trava quando o
conteúdo fica técnico. Comece com **20 minutos por dia, hoje**, lendo
documentação de verdade.

---

## 🌳 As três perguntas

### Pergunta 1 — Você já trabalha (ou já trabalhou) com TI?

| Resposta | Vá para |
|---|---|
| **Não** | → **Pergunta 1a** |
| **Sim** | → **Pergunta 2** |

### Pergunta 1a — Você vem de auditoria, direito, processos, compliance ou qualidade?

| Resposta | Vá para | Por quê |
|---|---|---|
| **Sim** | **[📋 GRC](paths/grc.md)** — 3 a 4 meses | É a rota mais curta que existe, e você já tem metade do que ela pede: leitura de norma, escrita formal e raciocínio de risco. Não precisa de Linux nem de programação |
| **Não** | **[🧱 Base Comum](FOUNDATIONS.md)** — 2 a 4 meses | Faça os 8 itens do núcleo e escolha a trilha no **[Checkpoint 1](checkpoints/cp1-base-comum.md)**, com informação em vez de palpite |

### Pergunta 2 — Seu dia a dia é mais…

| O que você faz | Vá para | Tempo |
|---|---|:--:|
| **Escrever código** | → **Pergunta 3a** | — |
| **Cuidar de servidor, rede, AD ou nuvem** | → **Pergunta 3b** | — |
| **Atender usuário / abrir e resolver chamado** | **[🔵 SOC / Blue Team](paths/soc.md)** | 4–6 meses |
| **Processo, auditoria, risco, contrato** | **[📋 GRC](paths/grc.md)** | 3–4 meses |

> **Suporte → SOC é a transição mais curta que existe em segurança.** Triar
> alerta é triar chamado com outro vocabulário: você já sabe priorizar, escalar,
> documentar e conversar com usuário nervoso. Falta a parte técnica, e ela é
> menor do que parece.

### Pergunta 3a — Você é dev. Você quer…

| Objetivo | Trilha | Tempo (vindo de dev) |
|---|---|:--:|
| **Achar bug no app dos outros** | **[🔴 Pentest](paths/pentest.md)** · **[🎯 Bug Bounty](paths/bug-bounty.md)** | 6 meses |
| **Impedir bug no código da casa** | **[🧩 AppSec](paths/appsec.md)** | 5–7 meses |
| **Automatizar segurança no pipeline** | **[⚙️ DevSecOps](paths/devsecops.md)** | 5 meses |
| **Ainda não sei** | **[🧩 AppSec](paths/appsec.md)** | É a mais fácil de mudar de ideia depois: serve de base para as outras três |

### Pergunta 3b — Você é infra. Sua infra é…

| Ambiente | Trilha | Tempo (vindo de infra) |
|---|---|:--:|
| **On-prem, Active Directory, servidor** | **[🔵 SOC](paths/soc.md)** · depois **[🚨 DFIR](paths/dfir.md)** | 3–4 meses |
| **Nuvem, containers, Kubernetes** | **[☁️ Cloud Security](paths/cloud-security.md)** | ~4 meses |
| **Pipeline, plataforma, automação** | **[⚙️ DevSecOps](paths/devsecops.md)** | ~7 meses |
| **Identidade, SSO, AD, acessos** | **[🔑 IAM](paths/iam.md)** | ~4 meses |

---

## 🗺️ A matriz completa — origem × destino

Origem determina o que você **pula**. Destino determina o que você **aprende**.

| Você vem de ↓ · Quer ir para → | SOC | GRC | CTI | AppSec | Cloud | Pentest | DevSecOps | DFIR | Malware/RE |
|---|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
| **Zero / fora de TI** | ●●● 8–10m | ●●● 6–8m | ●● 8m | ○ 17m+ | ○ 12m+ | ● 12–15m | ○ 18m+ | ○ 18m+ | ✕ |
| **Suporte / Helpdesk** | ●●● 4–6m | ●● 5m | ●● 6m | ○ 12m+ | ●● 8m | ●● 8m | ○ 12m+ | ●● 10m | ✕ |
| **Infra / Redes / AD** | ●●● 3–4m | ●● 4m | ● 5m | ○ 10m+ | ●●● 4m | ●●● 5m | ●● 7m | ●●● 6m | ● 15m+ |
| **Desenvolvedor** | ● 5m | ● 5m | ● 6m | ●●● 5–7m | ●● 6m | ●● 6m | ●●● 5m | ● 10m | ●● 10m+ |
| **Auditoria / Direito** | ● 8m | ●●● 3–4m | ●● 6m | ✕ | ○ | ✕ | ✕ | ○ | ✕ |

`●●●` rota curta e natural · `●●` rota boa, exige uma ponte · `●` possível, há rota melhor
`○` possível, caminho longo · `✕` não recomendado como primeira vaga

---

## ⛔ O que NÃO estudar agora

Estas áreas **não são um bom primeiro emprego** — e tudo bem. Não porque sejam
difíceis demais para você, mas porque **quase não existe vaga júnior nelas**, e
todas exigem uma base que se constrói *dentro* de outra função.

| Área | Por que não é porta de entrada | Volte quando |
|---|---|---|
| **Malware Analysis / Reverse Engineering** | Exige internals de sistema operacional, C e Assembly. Vaga júnior é rara. | Depois de 1–2 anos em SOC ou DFIR |
| **Red Team Operations** | É pentest avançado com simulação de adversário. A vaga é sênior por definição. | Depois de experiência real em pentest |
| **Criptografia** | É matemática aplicada. As vagas são de pesquisa ou de engenharia sênior. | Como aprofundamento, sempre. Como primeira vaga, nunca |
| **Purple Team** | Só existe onde já há um Red e um Blue maduros. Não é cargo júnior. | Depois de tempo em Blue Team |
| **Segurança OT / ICS** | Nicho industrial, exige contexto de planta e as vagas são geograficamente concentradas. | Se você já trabalha com automação industrial |
| **AI / LLM Security** | Novo e em alta, mas é **AppSec com um vetor a mais**. Sem AppSec, vira folclore. | Depois de dominar AppSec |

**Você pode estudar qualquer uma delas por prazer, a qualquer momento.**
Só não organize sua carreira em volta delas no primeiro ano.

---

## 🏆 Se você só tem tempo para três coisas

**Para começar do zero**

1. [Introdução à Cibersegurança](https://www.netacad.com/pt/courses/introduction-to-cybersecurity?courseLang=pt-BR) — Cisco 🇧🇷 · vocabulário e certificado
2. [Cyber Security 101](https://tryhackme.com/path/outline/introtocyber) — TryHackMe · 56 laboratórios no navegador
3. [OverTheWire — Bandit](https://overthewire.org/wargames/bandit/) · o terminal de verdade

**Prática, quando você parar de fazer curso**

1. [Web Security Academy](https://portswigger.net/web-security) — PortSwigger · o melhor material de segurança web que existe, e é gratuito
2. [LetsDefend](https://letsdefend.io/) · investigar alerta de verdade
3. [picoCTF](https://picoctf.org/) — Carnegie Mellon · a melhor rampa de CTF

**AppSec**

1. [Web Security Academy](https://portswigger.net/web-security) — PortSwigger
2. [Developing Secure Software (LFD121)](https://training.linuxfoundation.org/training/developing-secure-software-lfd121/) — OpenSSF · gratuito, com badge
3. [Secure Code Game](https://github.com/skills/secure-code-game) — GitHub · code review seguro no navegador

---

## 📅 Seu plano

| Você vem de… | Em 3 meses | Em 6 meses | Em 12 meses |
|---|---|---|---|
| **Zero** | Base Comum + [Checkpoint 1](checkpoints/cp1-base-comum.md) | Fase 2 da trilha + [Checkpoint 2](checkpoints/cp2-trilha.md) | Projeto, portfólio, candidatura |
| **TI** | Fase 2 + Checkpoint 2 | Projeto público + portfólio | Empregado, aprofundando |

---

## ❓ "E se eu escolher errado?"

Você não vai. As trilhas compartilham **60 a 70 % da base** — redes, sistema
operacional, HTTP e modelo de ameaça servem a todas elas. Trocar de trilha no
mês 4 custa **semanas**, não meses.

**Escolher errado é barato. Não escolher é caro.**

---

➡️ Escolheu? Vá para a sua trilha. Ainda não? Comece pela
**[Base Comum](FOUNDATIONS.md)** — ela serve para todas.
