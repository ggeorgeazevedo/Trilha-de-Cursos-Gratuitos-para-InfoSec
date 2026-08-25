# 🎯 Trilha — Bug Bounty

> **Para quem:** quem já tem base de web e quer caçar vulnerabilidades em programas públicos.
> **Primeira "vaga" realista:** não é um emprego — é um complemento, um portfólio e, para alguns, uma renda.
> **Tempo:** do zero **12–15 meses** até o primeiro achado válido · de pentest/dev **~4 meses**
> **É porta de entrada?** **Não como emprego.** É excelente como **portfólio** para conseguir um.

---

## ⚠️ Antes de começar

**1. Bug bounty não é uma carreira de entrada — é uma vitrine.**
Quase ninguém vive de bug bounty, e quem vive levou anos. O que ele faz muito
bem é **provar competência**: um relatório aceito num programa público vale mais
numa entrevista que qualquer certificado de curso gratuito. Encare como portfólio,
não como salário, e a decepção não acontece.

**2. Espere meses até o primeiro achado válido. Isso é normal.**
Os alvos populares estão saturados. Você vai passar semanas sem achar nada, ver
duplicata, receber "informativo". Isso não significa que você é ruim — significa
que você está começando, como todo mundo começou. Quem desiste no mês 2 desiste
cedo demais.

**3. O relatório é metade do valor.**
Um achado real com relatório ruim é rejeitado ou pago pela metade. Escrever o
passo a passo reproduzível, o impacto de negócio e a correção sugerida é uma
habilidade separada — e é a mesma que te contrata em pentest e AppSec. Estude-a
com o mesmo cuidado que estuda XSS.

---

## ✅ Pré-requisitos

| Preciso saber | Degrau | Onde consigo |
|---|:--:|---|
| **HTTP** — campo a campo | 5 · quebrar | [Base Comum · B.2](../FOUNDATIONS.md#b2--http--preste-atenção-especial-aqui) |
| **Web** — SQLi, XSS, SSRF, IDOR, autenticação | 5 · quebrar | [Web Security Academy](https://portswigger.net/web-security) |
| Linux | 2 · usar | [Base Comum · A.1](../FOUNDATIONS.md#a1--linux--escolha-um-não-faça-os-três) |
| Redes e DNS — para recon | 3 · operar | [Base Comum · Trilho B](../FOUNDATIONS.md#trilho-b--redes) |
| **Escrever relatório** | 4 · endurecer | [Bug Hunter University](https://bughunters.google.com/learn) |

**Não precisa:** Active Directory · forense · SIEM · nuvem · engenharia reversa.

---

## 🎯 Conhecimentos CORE

| | Conhecimento | Degrau | Como adquirir |
|:--:|---|:--:|---|
| 🟥 | **Vulnerabilidades web** — achar, explorar, medir impacto | 5 | [Web Security Academy](https://portswigger.net/web-security) |
| 🟥 | **HTTP a fundo** — sessão, origem, cabeçalho, cache | 5 | [Guia de HTTP](https://developer.mozilla.org/pt-BR/docs/Web/HTTP) |
| 🟥 | **Escrever relatório aceito** | 5 | [Bug Hunter University](https://bughunters.google.com/learn) |
| 🟥 | **Recon** — subdomínio, endpoint, superfície esquecida | 4 | [OSINT Framework](https://osintframework.com/) + prática |
| 🟥 | **APIs** — onde estão os bugs que sobraram | 4 | [API Penetration Testing](https://www.apisecuniversity.com/courses/api-penetration-testing) |
| 🟥 | **Escopo e ética** — o que você pode e não pode testar | 4 | Política de cada programa |

---

## 📚 Cursos

### Base de web — o núcleo

1. **[Web Security Academy](https://portswigger.net/web-security)** — PortSwigger 🇺🇸
   Faça todos os *Apprentice* e a maior parte dos *Practitioner*. Não há atalho.
2. **[Hacker101](https://www.hacker101.com/)** — HackerOne 🇺🇸 · vídeos voltados a bug bounty
3. **[OWASP Top 10](https://owasp.org/www-project-top-ten/)** 📖

### Relatório — a parte que quase ninguém estuda

- **[Bug Hunter University](https://bughunters.google.com/learn)** — Google 🇺🇸 📖
  Ensina a escrever um relatório que é **aceito**: o que torna um achado válido,
  o que o torna duplicata e o que o torna ruído.

### APIs — onde ainda há espaço

- **[API Penetration Testing](https://www.apisecuniversity.com/courses/api-penetration-testing)** — APIsec 🇺🇸
- **[OWASP API Security Top 10 and Beyond!](https://www.apisecuniversity.com/courses/owasp-api-security-top-10-and-beyond)** — APIsec 🇺🇸

### Base, se você ainda não tem

- **[Cyber Security 101](https://tryhackme.com/path/outline/introtocyber)** — TryHackMe 🇺🇸
- **[Linux 100: Fundamentals](https://tcm-sec.com/academy/linux-100-fundamentals/)** — TCM 🇺🇸

---

## 🧪 Laboratórios

| Lab | O que treinar |
|---|---|
| [Web Security Academy — labs](https://portswigger.net/web-security/all-labs) | A base inteira. É o lab mais importante da trilha |
| [Hacker101 CTF](https://ctf.hacker101.com/) | Achar sem roteiro — e ganhar convites para programas privados |
| [OWASP Juice Shop](https://owasp.org/www-project-juice-shop/) | Aplicação completa, bugs encadeados |
| [picoCTF](https://picoctf.org/) | Fundamentos quando você empacar |
| [HackerOne](https://hackerone.com/) · [Bugcrowd](https://www.bugcrowd.com/) | Programas públicos de verdade |

### 🛑 Pare de fazer curso aqui

> **Depois dos labs Practitioner da PortSwigger: pare.**
> Escolha **um** programa público com escopo amplo e passe duas semanas nele.
> Documente tudo que testou, inclusive o que não deu em nada.
>
> Bug bounty é a única trilha em que o "laboratório" e o "trabalho" são a mesma
> coisa. Mais um curso não vai te dar o primeiro achado — tempo de alvo vai.

---

## 🛠️ Projeto obrigatório

**Uma metodologia própria, escrita e publicada.**

Não é um relatório de bug — é o documento que descreve **como você caça**:

1. **Checklist de recon** — o que você faz nos primeiros 30 minutos num alvo novo.
2. **Checklist por classe de vulnerabilidade** — o que você testa para IDOR, para auth, para SSRF.
3. **Três writeups** de labs ou CTFs, explicando o **raciocínio**, não só o payload.
4. **Um relatório-modelo** no formato que você enviaria: passo a passo reproduzível, impacto, correção sugerida.
5. **Um registro de tentativas** — inclusive das que não deram em nada, com o que você aprendeu.

O item 5 é o que impressiona: mostra método, não sorte.

---

## 🟧 Should — depois do projeto, não antes

- **[Pentest](pentest.md)** — a trilha completa; bug bounty é um recorte dela
- **[AppSec](appsec.md)** — entender como o bug nasce faz você achar mais rápido
- **Automação de recon** — [Python Básico](https://solyd.com.br/treinamentos/python-basico/) 🇧🇷
- **Escolher um nicho** — web, API, mobile ou nuvem. Generalista compete com todo mundo

---

## 🔬 Deep dive

**Não é caminho crítico.**

- 🟨 **Mobile** — [Free Android Application Security](https://www.mobilehackinglab.com/course/free-android-application-security-course) · [Hextree](https://app.hextree.io/map/android)
- 🟨 **[Securing API Servers](https://www.apisecuniversity.com/courses/securing-api-servers)** — APIsec 🇺🇸
- ⬜ **Engenharia reversa** — [trilha de Malware/RE](malware-re.md), para bugs em binário

---

## 📈 Próximo nível profissional

```text
Bug bounty  ──┬──►  Pentester             (o portfólio abre a porta)
              ├──►  AppSec                (do achar para o impedir)
              ├──►  Pesquisa de segurança (CVE, 0-day, publicação)
              └──►  Caçador em tempo integral (raro, e leva anos)
```

---

## ✅ Checkpoint

**Você está pronto para caçar em programas públicos quando…**

- [ ] Completei os labs *Apprentice* e a maior parte dos *Practitioner* da PortSwigger
- [ ] Descrevo uma requisição HTTP campo a campo e digo o que cada cabeçalho protege
- [ ] Tenho um checklist de recon que eu mesmo escrevi
- [ ] Escrevo um relatório com passo a passo reproduzível, impacto e correção
- [ ] Leio a política de escopo de um programa e digo exatamente o que posso testar
- [ ] Explico por que um achado meu **não** seria aceito — e sei reconhecer isso antes de enviar
- [ ] Tenho três writeups públicos explicando raciocínio, não payload
- [ ] Aguento duas semanas sem achar nada e continuo
