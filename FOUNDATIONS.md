# 🧱 Base Comum

**A única base compartilhada por todas as trilhas.** Oito itens. Dois a quatro meses.

Se você está em dúvida sobre qual carreira seguir, faça isto e decida no
[Checkpoint 1](checkpoints/cp1-base-comum.md) — com informação, em vez de palpite.

---

## ⚠️ Antes de começar — três coisas honestas

**1. Não são oito cursos em sequência. São três trilhos em paralelo.**
Sistema operacional e redes não dependem um do outro: você não precisa de Linux
para entender TCP/IP, nem de TCP/IP para usar o terminal. Fazer um de cada vez
adiciona seis semanas de tempo morto. E o vocabulário de segurança roda junto
desde a primeira semana — não porque é fácil, mas porque é o que dá sentido
aos outros dois.

**2. Curso não ensina terminal. Terminal ensina terminal.**
Existem três cursos de Linux no catálogo e nenhum deles vai fazer você saber
usar Linux. O que faz é o [Bandit](https://overthewire.org/wargames/bandit/), e
ele é gratuito. **Para cada hora de curso, duas horas de teclado.**

**3. Dois a quatro meses é o número honesto, em meio período.**
Em tempo integral, corte pela metade. A 5 h por semana, dobre. O que não muda é
a ordem — e o fato de que ninguém pula o [Checkpoint](checkpoints/cp1-base-comum.md).

---

## 🗺️ Visão geral

```text
   semana 1 ─────────────────────────────────────────────── semana 8-16
      │
      ├─ TRILHO A · Máquina e sistema operacional ──────────────────┐
      │     Linux (usar) + Windows e Active Directory (conhecer)    │
      │                                                             │
      ├─ TRILHO B · Redes ──────────────────────────────────────────┤ paralelos
      │     TCP/IP · DNS · HTTP · TLS                               │
      │                                                             │
      └─ TRILHO C · Vocabulário de segurança ───────────────────────┘
            CIA · ameaça · vulnerabilidade · risco · controle
            roda junto do dia 1 — é o que dá sentido a A e B

      ESPINHA PARALELA · ~20 % do tempo, do dia 1 até sempre
      🇬🇧 inglês técnico (20 min/dia) · ⌨️ 1 lab por semana · ✍️ 1 writeup a cada 2 semanas

                                   ▼
                        ✅ CHECKPOINT 1 → escolha a trilha
```

---

## Trilho A — Máquina e sistema operacional

### A.1 · Linux — **escolha UM** (não faça os três)

| Se você… | Faça | Por quê |
|---|---|---|
| **prefere português e quer certificado** ⭐ | [Linux Fundamentos](https://www.eucapacito.com.br/curso-ec/linux-fundamentos/) — FIAP / EuCapacito 🇧🇷 | Sem barreira de idioma, emite certificado |
| **lê inglês e quer o mais direto ao ponto** ⭐ | [Linux 100: Fundamentals](https://tcm-sec.com/academy/linux-100-fundamentals/) — TCM Security 🇺🇸 | Feito por quem trabalha com segurança, curto e certificado |
| **quer o mais completo** | [Introduction to Linux (LFS101)](https://training.linuxfoundation.org/training/introduction-to-linux/) — Linux Foundation 🇺🇸 | O mais denso dos três — e mesmo assim para no degrau *usar* |

> **Fazer os três não acelera nada.** Os três cobrem o mesmo degrau. O que
> aprofunda é o item A.2, não um quarto curso.

### A.2 · Terminal de verdade — **obrigatório**

| Recurso | O que fazer |
|---|---|
| [OverTheWire — Bandit](https://overthewire.org/wargames/bandit/) 🧪 | Faça os primeiros ~20 níveis **em paralelo com o curso**, não depois. Um nível por dia é ritmo suficiente |

Bandit é o antídoto do *"fiz três cursos de Linux e não sei usar Linux"*. Você
vai errar, procurar, ler `man`, e é exatamente isso que constrói a habilidade.

### A.3 · Windows e Active Directory — **a parte que quase todo roadmap esquece**

A maioria absoluta dos alertas que um SOC tria é Windows, Active Directory e
EDR. O pentest interno é 80 % Active Directory. Se você só aprender Linux, vai
ficar de fora do trabalho que existe.

| Recurso | Papel | Para quem |
|---|---|---|
| [Active Directory Domain Services](https://learn.microsoft.com/en-us/training/paths/active-directory-domain-services/) — Microsoft Learn 🇺🇸 | 📘 Curso, 5 módulos | Todo mundo. É o item 6 do núcleo |
| [Windows Fundamentals](https://app.letsdefend.io/training/lessons/windows-fundamentals) — LetsDefend 🇺🇸 | 📘 Curso | Quem vai para SOC ou DFIR |
| [Sysinternals](https://learn.microsoft.com/en-us/sysinternals/) — Microsoft 🇺🇸 | 📖 Referência | Instale Process Explorer, Autoruns e Procmon e olhe a sua própria máquina |
| [GOAD — Game of Active Directory](https://github.com/Orange-Cyberdefense/GOAD) 🇺🇸 | 🧪 Lab | Depois do Checkpoint 1, se sua trilha for SOC, DFIR ou Pentest. Comece pela variante MINILAB (2 VMs) |

---

## Trilho B — Redes

### B.1 · Fundamentos — **escolha UM**

| Se você… | Faça |
|---|---|
| **quer português, certificado e o padrão de mercado** ⭐ | [Conceitos Básicos de Redes](https://www.netacad.com/pt/courses/networking-basics?courseLang=pt-BR) — Cisco 🇧🇷 |
| **já sabe redes e quer só o recorte de segurança** | [Network Fundamentals](https://app.letsdefend.io/training/lessons/network-fundamentals) — LetsDefend 🇺🇸 |

Opcional depois, se você gostou: [Dispositivos de Rede e Configuração Inicial](https://www.netacad.com/pt/courses/networking-devices-and-initial-configuration?courseLang=pt-BR) — Cisco.

### B.2 · HTTP — **preste atenção especial aqui**

| Recurso | Papel |
|---|---|
| [Guia de HTTP](https://developer.mozilla.org/pt-BR/docs/Web/HTTP) — MDN 🇧🇷 | 📖 Referência |
| [Cloudflare Learning Center](https://www.cloudflare.com/learning/) 🇺🇸🇧🇷 | 📖 Referência — abra quando DNS, TLS ou DDoS travarem |

> **Request, response, header, cookie, sessão, status code, CORS, same-origin
> policy.** Quase toda vulnerabilidade web é um mal-entendido sobre uma dessas
> coisas. Se você entender HTTP de verdade, AppSec, pentest web e bug bounty
> ficam três vezes mais fáceis — e detecção de ataque web em SOC também.

### B.3 · Ver o tráfego acontecer

| Recurso | O que fazer |
|---|---|
| [Wireshark — guia e capturas de exemplo](https://www.wireshark.org/docs/) 🇺🇸 | 📖 Baixe uma captura de exemplo, abra e ache um handshake TCP. Ninguém aprende TCP/IP só na teoria |

---

## Trilho C — Vocabulário de segurança

### C.1 · Introdução — **escolha UM** (a tabela tem doze; você faz um)

| Se você… | Faça | Por quê |
|---|---|---|
| **quer português, certificado e o caminho mais curto** ⭐ | [Introdução à Cibersegurança](https://www.netacad.com/pt/courses/introduction-to-cybersecurity?courseLang=pt-BR) — Cisco 🇧🇷 | ~15 h, padrão de mercado, emite badge |
| **lê inglês e quer material mais denso** | [Practical Security Fundamentals](https://tcm-sec.com/academy/practical-security-fundamentals/) — TCM 🇺🇸 | De instrutor com prática de campo |
| **é servidor público ou quer contexto brasileiro** | [Segurança da Informação para Todos](https://www.escolavirtual.gov.br/curso/1256) — ENAP 🇧🇷 | Gratuito, certificado, contexto de governo |
| **quer uma certificação gratuita no currículo** | [Fortinet Certified Fundamentals (FCF)](https://training.fortinet.com/local/staticpage/view.php?page=fcf_cybersecurity) 🇺🇸 | Treinamento e exame gratuitos |

As outras oito opções estão no [catálogo](CATALOG.md#-introdução-à-segurança).
**Fazer duas não acelera nada** — elas cobrem o mesmo conteúdo.

### C.2 · Prática integrada — **este é o item que amarra tudo**

| Recurso | Papel |
|---|---|
| [Cyber Security 101](https://tryhackme.com/path/outline/introtocyber) — TryHackMe 🇺🇸 | 📘 14 módulos, 56 laboratórios no navegador (~46 h) |

Cobre redes, criptografia, Linux, Windows e noções de ataque e defesa — tudo com
laboratório. **Use junto com o curso do item C.1, não no lugar dele.**

> Ainda perdido? [Pre Security](https://tryhackme.com/path/outline/presecurity) —
> TryHackMe vem antes: se "rede" e "terminal" ainda são palavras vazias, comece aí.

---

## 🇬🇧 Espinha paralela — não pule

| Hábito | Frequência | Por quê |
|---|---|---|
| **Ler inglês técnico** | 20 min/dia | ~70 % do bom material gratuito é em inglês. É pré-requisito real |
| **Um laboratório** | 1 por semana | A regra é **1:2** — para cada hora de curso, duas de teclado |
| **Um writeup** | 1 a cada 2 semanas | É o único artefato que um recrutador consegue avaliar sem te entrevistar |

Comece o writeup agora, no nível zero. *"Como eu resolvi o Bandit nível 7"* é um
writeup perfeitamente válido, e daqui a seis meses você vai ter trinta.

---

## 🚫 O que **não** fazer nesta fase

- **Não** faça um segundo curso de introdução à segurança. Faça um laboratório.
- **Não** comece Python ainda, a menos que sua trilha provável seja AppSec ou DevSecOps ([veja a tabela de profundidade](PREREQUISITES.md#até-onde-estudar-cada-coisa)).
- **Não** abra Reverse Engineering, Malware, Criptografia ou Purple Team — [aqui está o porquê](START-HERE.md#-o-que-não-estudar-agora).
- **Não** tente aprender AWS, Azure e GCP ao mesmo tempo. Nem um, por enquanto.
- **Não** colecione certificados de curso gratuito. Ninguém contrata por eles; contratam pelo que você mostra.

---

## ✅ Terminou?

Vá para o **[Checkpoint 1](checkpoints/cp1-base-comum.md)**. São nove
competências demonstráveis — nenhuma delas é "concluí o curso X".

Se marcar seis ou mais, escolha sua trilha em [START-HERE.md](START-HERE.md).
Se marcar menos, o problema não é falta de curso: é falta de teclado.
