# 🧠 Trilha — Threat Intelligence (CTI)

> **Para quem:** quem gosta de pesquisar, ler e escrever — inclusive quem vem de jornalismo, pesquisa, inteligência, análise de dados ou administração.
> **Primeira vaga realista:** Analista de Threat Intelligence júnior
> **Tempo:** do zero **~8 meses** · de SOC **~4 meses** · de área analítica não técnica **~6 meses**
> **É porta de entrada?** **Sim** — e é a mais subestimada das três.

---

## ⚠️ Antes de começar

**1. CTI é uma profissão de escrita, e quase ninguém avisa isso.**
O produto do seu trabalho é um **relatório que muda uma decisão**. Se o time de
detecção não mudou nada depois de ler o que você escreveu, você produziu
curiosidade, não inteligência. A habilidade central não é achar IOC — é
transformar observação em avaliação com nível de confiança declarado.

**2. Exige menos base técnica que SOC — mas exige mais rigor.**
Você não precisa administrar servidor nem programar. Precisa saber avaliar
fonte, separar fato de inferência, dizer "confiança baixa" quando é baixa, e
não repetir manchete de fornecedor como se fosse achado próprio. Esse rigor é
o que separa CTI de recorte de notícia.

**3. O mercado júnior é menor que o de SOC — planeje a entrada.**
Há menos vagas "CTI júnior" do que "SOC L1". Duas rotas funcionam: entrar em
SOC e migrar em 12–18 meses, ou entrar direto com **portfólio público** — três
relatórios bem escritos sobre ameaças reais valem mais que qualquer certificado
nesta área, porque são exatamente o entregável da vaga.

---

## ✅ Pré-requisitos

| Preciso saber | Degrau | Onde consigo |
|---|:--:|---|
| Vocabulário de segurança | 2 · usar | [Base Comum · Trilho C](../FOUNDATIONS.md#trilho-c--vocabulário-de-segurança) |
| Redes — o suficiente para entender infraestrutura de atacante | 2 · usar | [Base Comum · Trilho B](../FOUNDATIONS.md#trilho-b--redes) |
| **Escrita analítica** — afirmar, fundamentar, declarar confiança | 3 · operar | Prática. Escreva desde a primeira semana |
| **OSINT** — pesquisar sem deixar rastro e sem se enganar | 3 · operar | [Introduction to OSINT](https://www.centri.org/courses/introduction-to-osint) |
| Windows e Linux — reconhecer o que o atacante faz | 2 · usar | [Base Comum · Trilho A](../FOUNDATIONS.md#trilho-a--máquina-e-sistema-operacional) |

**Não precisa:** programar · engenharia reversa · SIEM avançado · pentest ·
nuvem. Na [tabela de profundidade](../PREREQUISITES.md#até-onde-estudar-cada-coisa),
CTI é a única carreira em que **MITRE ATT&CK é degrau 5** e quase todo o resto é 1 ou 2.

---

## 🎯 Conhecimentos CORE

| | Conhecimento | Degrau | Como adquirir |
|:--:|---|:--:|---|
| 🟥 | **MITRE ATT&CK** — mapear, pivotar, encontrar lacuna | 5 | [ATT&CK Cyber Threat Intelligence](https://attack.mitre.org/resources/learn-more-about-attack/training/cti/) |
| 🟥 | **Ciclo de inteligência** — requisito, coleta, análise, disseminação | 4 | [Cyber Threat Intelligence 101](https://arcx.io/courses/cyber-threat-intelligence-101) |
| 🟥 | **OSINT** com método e higiene operacional | 3 | [Introduction to OSINT](https://www.centri.org/courses/introduction-to-osint) |
| 🟥 | **IOC × IOA × TTP** — e por que a pirâmide da dor importa | 4 | [ATT&CK Fundamentals](https://attack.mitre.org/resources/learn-more-about-attack/training/attack-fundamentals/) |
| 🟥 | **Escrita analítica** — BLUF, níveis de confiança, hipóteses concorrentes | 4 | Prática — ver *Projeto obrigatório* |
| 🟥 | **Atores e vetores** — como se classifica e por que importa | 3 | [Cyber Threat Intelligence 101](https://arcx.io/courses/cyber-threat-intelligence-101) |

---

## 📚 Cursos

### Núcleo — nesta ordem

1. **[Cyber Threat Intelligence 101](https://arcx.io/courses/cyber-threat-intelligence-101)** — arcX 🇺🇸 · ~4 h · **gratuito com certificação FTIA**
   Ciclo de inteligência, atores, vetores, lei e ética, com casos reais (APT1,
   SolarWinds, Stuxnet). É o melhor ponto de partida gratuito de CTI que existe.
2. **[ATT&CK Fundamentals](https://attack.mitre.org/resources/learn-more-about-attack/training/attack-fundamentals/)** — MITRE 🇺🇸
3. **[ATT&CK Cyber Threat Intelligence](https://attack.mitre.org/resources/learn-more-about-attack/training/cti/)** — MITRE 🇺🇸
   Treinamento oficial do time do ATT&CK, feito especificamente para CTI.
4. **[Introduction to OSINT](https://www.centri.org/courses/introduction-to-osint)** — Centri 🇺🇸 · certificado
   Também vem dentro do [BTJA](https://www.centri.org/courses/blue-team-junior-analyst-pathway-bundle).

### Contexto operacional — para escrever para quem vai usar

- **[Blue Team Junior Analyst (BTJA)](https://www.centri.org/courses/blue-team-junior-analyst-pathway-bundle)** — Centri 🇺🇸 · entender o consumidor do seu relatório
- **[TTP-Based Threat Hunting and Detection Engineering](https://attack.mitre.org/resources/learn-more-about-attack/training/threat-hunting/)** — MITRE 🇺🇸 · como a inteligência vira detecção
- **[Phishing Email Analysis](https://app.letsdefend.io/training/lessons/phishing-email-analysis)** — LetsDefend 🇺🇸 · phishing é a fonte de coleta mais acessível que você tem

### Referências que você vai abrir toda semana

- **[MITRE ATT&CK](https://attack.mitre.org/)** 📖 — a base de conhecimento
- **[OSINT Framework](https://osintframework.com/)** 📖 — índice de ferramentas
- **[Sigma](https://github.com/SigmaHQ/sigma)** 📖 — como sua análise vira regra de detecção

---

## 🧪 Laboratórios

| Prática | O que treinar |
|---|---|
| [Introduction to OSINT](https://www.centri.org/courses/introduction-to-osint) + exercícios próprios | Pesquisar uma infraestrutura sem se expor |
| [CyberDefenders](https://cyberdefenders.org/) | Desafios com TTPs de APTs reais |
| [Blue Team Labs Online](https://blueteamlabs.online/) | Investigações que produzem os dados que você depois analisa |
| **Rastrear um grupo real** | Escolha um grupo do ATT&CK e reconstrua a campanha a partir de fontes abertas |

### 🛑 Pare de fazer curso aqui

> **Depois do CTI 101 e do treinamento de ATT&CK: pare.**
> Escolha **um grupo de ameaça real**, leia tudo que houver de fonte aberta
> sobre ele e **escreva três relatórios**. Publique.
>
> Em CTI, o portfólio *é* o produto do trabalho. Um analista que já publicou
> três relatórios bem estruturados demonstra a competência inteira da vaga —
> nenhum curso faz isso por você.

---

## 🛠️ Projeto obrigatório

**Três relatórios de inteligência publicados, sobre ameaças reais.**

Cada um deve ter:

1. **BLUF** — a conclusão nas três primeiras linhas. Se o leitor parar aí, ele já decidiu algo.
2. **Requisito de inteligência** — que pergunta este relatório responde, e para quem.
3. **Achados** com fonte citada, separando **fato** de **inferência**.
4. **Mapeamento ATT&CK** das TTPs, com justificativa de cada técnica.
5. **Nível de confiança** declarado (alta / média / baixa) **e por quê**.
6. **Recomendações acionáveis** — o que detecção, GRC ou infraestrutura deve fazer amanhã.

Sugestões de tema: uma campanha de phishing que atingiu o Brasil; um grupo de
ransomware ativo no seu setor; a evolução de TTPs de um grupo do ATT&CK ao longo
de dois anos.

> Regra de ouro: se você não conseguiu escrever a seção de recomendações, você
> escreveu um resumo de notícia, não inteligência. Volte para o requisito.

---

## 🟧 Should — depois do projeto, não antes

- **MISP** — plataforma aberta de compartilhamento de inteligência
- **TLP** — protocolo de semáforo para classificar o que pode ser compartilhado
- **Análise de hipóteses concorrentes (ACH)** — método estruturado que evita viés
- **Diamond Model** e **Cyber Kill Chain** — modelos complementares ao ATT&CK
- **[Malware Analysis Fundamentals](https://app.letsdefend.io/training/lessons/malware-analysis-fundamentals)** — triagem comportamental, o suficiente para entender relatório técnico
- **Idiomas** — russo, mandarim ou espanhol ampliam muito sua coleta

---

## 🔬 Deep dive

**Não é caminho crítico.**

- 🟨 **[ATT&CK Based SOC Assessments](https://attack.mitre.org/resources/learn-more-about-attack/training/soc-assessments/)** — avaliar cobertura de detecção
- 🟨 **[Foundations of Operationalizing MITRE ATT&CK v13](https://www.academy.attackiq.com/courses/foundations-of-operationalizing-mitre-attck-v13)** — AttackIQ 🇺🇸 · com certificado
- 🟨 **[ATT&CK Adversary Emulation](https://attack.mitre.org/resources/learn-more-about-attack/training/adversary-emulation/)** — emular o que você analisou
- ⬜ **Engenharia reversa** — [trilha de Malware/RE](malware-re.md), só depois de 1–2 anos na área

---

## 📈 Próximo nível profissional

```text
CTI Jr.  ──┬──►  CTI pleno / sênior       (requisitos, programa, stakeholders)
           ├──►  Threat Hunter            (hipótese a partir de inteligência)
           ├──►  Detection Engineer       (inteligência vira regra)
           └──►  Adversary Emulation      (Purple Team, simulação)
```

---

## ✅ Checkpoint

**Você está pronto para se candidatar a CTI júnior quando…**

- [ ] Escrevo um relatório com BLUF, fontes citadas e nível de confiança declarado
- [ ] Separo, no meu próprio texto, o que é fato do que é inferência
- [ ] Mapeio uma campanha para o ATT&CK e **justifico** cada técnica escolhida
- [ ] Explico a pirâmide da dor e digo por que hash é o indicador mais fraco
- [ ] Pesquiso uma infraestrutura suspeita sem me expor e sem alertar o alvo
- [ ] Explico o ciclo de inteligência e digo em qual etapa a maioria dos times falha
- [ ] Digo o que um analista de SOC faria com o meu relatório — e ajusto para que ele consiga
- [ ] Tenho três relatórios publicados

---

📌 Achou um recurso gratuito e oficial que deveria estar aqui?
Veja [como contribuir](../CONTRIBUTING.md).
