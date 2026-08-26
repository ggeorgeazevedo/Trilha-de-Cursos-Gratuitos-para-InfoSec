# 🚨 Trilha — DFIR (Forense Digital e Resposta a Incidentes)

> **Para quem:** quem já está em SOC ou infraestrutura e quer investigar o que aconteceu, não só detectar.
> **Primeira vaga realista:** Analista de Resposta a Incidentes Jr. — quase sempre **depois** de SOC
> **Tempo:** do zero **18 meses+** · de SOC **~6 meses** · de infra **~6 meses**
> **É porta de entrada?** **Raramente.** A rota normal é SOC → IR → forense.

---

## ⚠️ Antes de começar

**1. São duas profissões, não uma — e a diferença são oito meses.**
**Resposta a incidente de primeira linha** (conter, escalar, coordenar) é
intermediária e alcançável via SOC. **Forense a fundo** (sistemas de arquivos,
memória, antiforense, cadeia de custódia) é avançada e leva bem mais tempo. Este
roadmap trata as duas separadamente porque tratá-las juntas é o que faz as
pessoas se frustrarem.

**2. Windows é o sistema de trabalho — e o menos estudado.**
Registro, prefetch, MFT, Shimcache, Event Log, memória. A
[tabela de profundidade](../PREREQUISITES.md#até-onde-estudar-cada-coisa) marca
Windows/AD como degrau **5** para DFIR — o único lugar onde ele aparece no topo.
Se você estudar só Linux, vai investigar o sistema errado.

**3. Você vai errar, e a documentação é o que te protege.**
Em forense, uma conclusão mal fundamentada pode ir parar num processo
trabalhista ou judicial. Anotar o que você fez, quando, com qual ferramenta e
com qual hash não é burocracia — é a diferença entre uma investigação e uma
opinião.

---

## ✅ Pré-requisitos

| Preciso saber | Degrau | Onde consigo |
|---|:--:|---|
| **Windows e Active Directory** | 5 · internals | [Base Comum · A.3](../FOUNDATIONS.md#a3--windows-e-active-directory--a-parte-que-quase-todo-roadmap-esquece) + [Sysinternals](https://learn.microsoft.com/en-us/sysinternals/) |
| **Linux** — operar e endurecer | 4 · endurecer | [Base Comum · A.1](../FOUNDATIONS.md#a1--linux--escolha-um-não-faça-os-três) |
| **Redes** — reconstruir o que passou | 4 · endurecer | [Base Comum · Trilho B](../FOUNDATIONS.md#trilho-b--redes) + [Wireshark](https://www.wireshark.org/docs/) |
| **Log e SIEM** | 4 · endurecer | [trilha de SOC](soc.md) |
| Experiência de SOC | — | [trilha de SOC](soc.md) — é o caminho normal de entrada |

**Não precisa (para a 1ª linha):** Assembly · engenharia reversa · programação avançada.

---

## 🎯 Conhecimentos CORE

| | Conhecimento | Degrau | Como adquirir |
|:--:|---|:--:|---|
| 🟥 | **Artefatos de Windows** — registro, event log, execução, persistência | 5 | [Sysinternals](https://learn.microsoft.com/en-us/sysinternals/) + [CyberDefenders](https://cyberdefenders.org/) |
| 🟥 | **Timeline** — reconstruir a ordem dos fatos | 4 | [Blue Team Labs Online](https://blueteamlabs.online/) |
| 🟥 | **Análise de rede** — pcap, fluxo, C2 | 4 | [Wireshark](https://www.wireshark.org/docs/) + [CyberDefenders](https://cyberdefenders.org/) |
| 🟥 | **Processo de resposta** — detectar, conter, erradicar, recuperar, aprender | 4 | [Blue Team Junior Analyst (BTJA)](https://www.centri.org/courses/blue-team-junior-analyst-pathway-bundle) |
| 🟥 | **Cadeia de custódia e documentação** | 4 | Prática — ver *Projeto obrigatório* |
| 🟥 | **MITRE ATT&CK** — mapear o que o atacante fez | 4 | [ATT&CK Fundamentals](https://attack.mitre.org/resources/learn-more-about-attack/training/attack-fundamentals/) |

---

## 📚 Cursos

### Base defensiva

1. **[Blue Team Junior Analyst (BTJA)](https://www.centri.org/courses/blue-team-junior-analyst-pathway-bundle)** — Centri 🇺🇸 · inclui um módulo de Forense Digital
2. **[SOC Fundamentals](https://app.letsdefend.io/training/lessons/soc-fundamentals)** — LetsDefend 🇺🇸
3. **[Windows Fundamentals](https://app.letsdefend.io/training/lessons/windows-fundamentals)** — LetsDefend 🇺🇸

### Artefatos e ferramentas

- **[Sysinternals](https://learn.microsoft.com/en-us/sysinternals/)** — Microsoft 🇺🇸 📖
  Process Explorer, Autoruns, Procmon, Sysmon. Instale e investigue a **sua própria máquina** primeiro.
- **[Wireshark — guia e capturas](https://www.wireshark.org/docs/)** 🇺🇸 📖
- **[Active Directory Domain Services](https://learn.microsoft.com/en-us/training/paths/active-directory-domain-services/)** — Microsoft Learn 🇺🇸

### Ameaça e detecção

- **[ATT&CK Fundamentals](https://attack.mitre.org/resources/learn-more-about-attack/training/attack-fundamentals/)** — MITRE 🇺🇸
- **[TTP-Based Threat Hunting and Detection Engineering](https://attack.mitre.org/resources/learn-more-about-attack/training/threat-hunting/)** — MITRE 🇺🇸
- **[Malware Analysis Fundamentals](https://app.letsdefend.io/training/lessons/malware-analysis-fundamentals)** — LetsDefend 🇺🇸 · triagem, não engenharia reversa

> ⚠️ *Digital Forensics Basics* (Cybrary) saiu do caminho crítico — desde
> 24/07/2025 a gratuidade é incerta. Continua no [catálogo](../CATALOG.md)
> marcado **`a validar`**.

---

## 🧪 Laboratórios

**Esta é a trilha com a maior proporção de laboratório.** Curso aqui é minoria.

| Lab | O que treinar |
|---|---|
| [CyberDefenders](https://cyberdefenders.org/) | Investigações de disco, memória e rede baseadas em incidentes reais |
| [Blue Team Labs Online](https://blueteamlabs.online/) | Desafios com dump de memória, phishing, pcap e log |
| [LetsDefend](https://letsdefend.io/) | Alerta ponta a ponta, do jeito que chega no plantão |
| [GOAD](https://github.com/Orange-Cyberdefense/GOAD) | Ataque um AD **e depois investigue o próprio ataque** |
| **Sua máquina** | Rode Sysinternals e explique cada processo em execução |

### 🛑 Pare de fazer curso aqui

> **Depois do BTJA e de um curso de Windows: pare.**
> Vá para o [CyberDefenders](https://cyberdefenders.org/) e resolva **cinco
> investigações completas**, escrevendo o laudo de cada uma.
>
> Em DFIR, não existe substituto para tempo com evidência na mão. Curso te dá o
> vocabulário; caso te dá a profissão.

---

## 🛠️ Projeto obrigatório

**Um incidente que você provocou, investigou e documentou.**

1. Suba o [GOAD](https://github.com/Orange-Cyberdefense/GOAD) ou duas VMs suas.
2. **Execute um ataque** — algo simples: acesso inicial, persistência, movimento lateral.
3. **Apague as pistas óbvias** e depois investigue como se não soubesse o que aconteceu.
4. **Produza um laudo**: linha do tempo, artefatos com hash, o que foi confirmado, o que ficou como hipótese e o **nível de confiança** de cada conclusão.
5. **Mapeie no ATT&CK** cada técnica que você encontrou.
6. **Escreva as recomendações**: o que teria detectado isso antes, e o que teria impedido.

Investigar um ataque que você mesmo fez é o melhor exercício de DFIR que existe —
você tem o gabarito para conferir se sua reconstrução está certa.

---

## 🟧 Should — depois do projeto, não antes

- **Forense de memória** — Volatility, e o que só existe na RAM
- **Forense de disco** — Autopsy, MFT, journal, arquivos deletados
- **Antiforense** — o que o atacante apaga e o que ele não consegue apagar
- **[Threat Intelligence](threat-intel.md)** — para saber o que procurar
- **Aspectos jurídicos** — cadeia de custódia, admissibilidade, LGPD numa investigação

---

## 🔬 Deep dive

**Não é caminho crítico.**

- 🟨 **[Malware — triagem](malware-re.md)** — o passo natural depois de forense
- 🟨 **[Sigma](https://github.com/SigmaHQ/sigma)** — transformar o que você achou em detecção
- ⬜ **Engenharia reversa** — [Reverse Engineering 101](https://malwareunicorn.org/workshops/re101.html) · [OpenSecurityTraining2](https://ost2.fyi/)
- ⬜ **OT/ICS** — [ICS300](https://ics-training.inl.gov/learn/courses/352/industrial-control-system-cybersecurity-ics300-training), só se você já atua em ambiente industrial

---

## 📈 Próximo nível profissional

```text
IR Jr.  ──┬──►  Forense sênior            (disco, memória, judicial)
          ├──►  Threat Hunter             (proativo, hipótese)
          ├──►  Detection Engineer        (o achado vira regra)
          └──►  Líder de resposta (IRT)   (coordenação, crise, comunicação)
```

---

## ✅ Checkpoint

**Você está pronto para se candidatar a IR júnior quando…**

- [ ] Reconstruo uma linha do tempo a partir de log e artefatos, e digo o que é fato e o que é hipótese
- [ ] Explico onde o Windows registra execução de programa — e cito três artefatos diferentes
- [ ] Abro um pcap e identifico tráfego de comando e controle
- [ ] Explico as fases de resposta a incidente e o que **não** fazer em cada uma
- [ ] Documento uma investigação com hash, horário e ferramenta usada em cada passo
- [ ] Mapeio o que encontrei no ATT&CK e derivo uma recomendação de detecção
- [ ] Digo por que desligar a máquina pode destruir evidência — e quando desligar mesmo assim
- [ ] Tenho cinco investigações resolvidas e um laudo próprio publicado
