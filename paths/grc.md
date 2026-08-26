# 📋 Trilha — GRC (Governança, Risco e Compliance)

> **Para quem:** quem vem de auditoria, direito, processos, qualidade ou administração — e para quem quer segurança sem carreira técnica profunda.
> **Primeira vaga realista:** Analista de GRC / Privacidade / Compliance júnior
> **Tempo:** do zero **6–8 meses** · de auditoria/direito **3–4 meses**
> **É porta de entrada?** **Sim — e é a rota mais curta deste repositório.**

---

## ⚠️ Antes de começar

**1. É a única trilha em que base técnica profunda é opcional — e isso tem preço.**
Você não precisa de Linux, redes avançadas nem programação para a primeira vaga.
Mas GRC sem **noção de arquitetura de TI** vira burocracia: você escreve controles
que ninguém consegue implementar, e sua carreira estaciona por volta do ano 2.
Reserve tempo para entender, em linhas gerais, como um sistema real funciona.

**2. Sua vantagem competitiva é escrever, não decorar norma.**
Todo mundo consegue ler o CIS Controls. Poucos conseguem transformar um risco
difuso em um parágrafo que um diretor entende e um técnico consegue executar.
Se você vem de auditoria, direito ou processos, **você já tem metade da vaga** —
falta o vocabulário técnico, e ele é menor do que parece.

**3. Este repositório tem, sem alarde, o melhor material gratuito de GRC em português do Brasil.**
A trilha do ENAP (LGPD + CIS Controls, sete cursos com certificado) é gratuita,
oficial e quase ninguém sabe que existe. Some NIST CSF 2.0 e você tem uma base
melhor do que a de muita gente já empregada na área.

---

## ✅ Pré-requisitos

| Preciso saber | Degrau | Onde consigo |
|---|:--:|---|
| Vocabulário de segurança — ativo, ameaça, vulnerabilidade, risco, controle | 2 · usar | [Base Comum · Trilho C](../FOUNDATIONS.md#trilho-c--vocabulário-de-segurança) |
| Conceito de risco — probabilidade × impacto, tratamento, apetite | 3 · operar | [NIST CSF 2.0](https://www.nist.gov/cyberframework) + os cursos abaixo |
| Escrita formal — política, procedimento, relatório | 3 · operar | Prática. Não existe curso que substitua escrever |
| Noção de arquitetura de TI — o que é servidor, rede, nuvem, identidade | 1 · conhecer | [Base Comum · Trilhos A e B](../FOUNDATIONS.md) — versão leve |

**Não precisa:** programar · Linux além do vocabulário · pentest · SIEM ·
engenharia reversa · nuvem a fundo. Na
[tabela de profundidade](../PREREQUISITES.md#até-onde-estudar-cada-coisa), a
linha de Linux para GRC é **1** — conhecer, não usar.

---

## 🎯 Conhecimentos CORE

| | Conhecimento | Degrau | Como adquirir |
|:--:|---|:--:|---|
| 🟥 | **Risco** — identificar, medir, tratar, aceitar, registrar | 5 | [NIST CSF 2.0](https://www.nist.gov/cyberframework) + risk register próprio |
| 🟥 | **CIS Controls** — os 18 controles e como priorizá-los | 4 | [Introdução ao CIS Controls](https://www.escolavirtual.gov.br/curso/1153) + os três módulos |
| 🟥 | **LGPD** — bases legais, direitos do titular, papel do encarregado | 4 | [Fundamentos da LGPD](https://www.escolavirtual.gov.br/curso/603) |
| 🟥 | **NIST CSF 2.0** — as seis funções e como fazer um perfil | 4 | [NIST Cybersecurity Framework 2.0](https://www.nist.gov/cyberframework) |
| 🟥 | **Escrever política e procedimento** que alguém consiga seguir | 4 | Prática — ver *Projeto obrigatório* |
| 🟥 | **Mapear risco → controle → evidência** | 4 | CIS + NIST CSF aplicados a um caso real |

---

## 📚 Cursos

### Frameworks — o núcleo, nesta ordem

1. **[Introdução ao CIS Controls](https://www.escolavirtual.gov.br/curso/1153)** — ENAP 🇧🇷 · certificado
2. **[CIS Controls 1 a 6](https://www.escolavirtual.gov.br/curso/1073)** · **[7 a 12](https://www.escolavirtual.gov.br/curso/1132)** · **[13 a 18](https://www.escolavirtual.gov.br/curso/1154)** — ENAP 🇧🇷
   São três cursos, mas **contam como um item**: é o mesmo framework em três partes.
3. **[NIST Cybersecurity Framework 2.0](https://www.nist.gov/cyberframework)** — NIST 🇺🇸🇧🇷 · 📖 referência
   Documento, *Quick Start Guides*, perfis e mapeamentos — tudo gratuito, e há tradução.
   Leia os *Quick Start Guides* primeiro; o documento completo é referência de consulta.

### Privacidade — a especialidade com mais vaga aberta no Brasil

1. **[Fundamentos da Lei Geral de Proteção de Dados (LGPD)](https://www.escolavirtual.gov.br/curso/603)** — ENAP 🇧🇷
2. **[Como implementar a LGPD](https://www.escolavirtual.gov.br/curso/529)** — ENAP 🇧🇷
3. **[Atuação do Encarregado na LGPD](https://www.escolavirtual.gov.br/curso/1041)** — ENAP 🇧🇷

### Base de segurança — escolha UM

| Se você… | Faça |
|---|---|
| **quer português, certificado e o mais curto** ⭐ | [Introdução à Cibersegurança](https://www.netacad.com/pt/courses/introduction-to-cybersecurity?courseLang=pt-BR) — Cisco 🇧🇷 |
| **quer contexto de setor público** | [Fundamentos de Segurança da Informação na Transformação Digital](https://www.escolavirtual.gov.br/curso/916) — ENAP 🇧🇷 |

### Nuvem e identidade — quando a empresa tiver

- **[Introdução a conceitos de segurança, conformidade e identidade](https://learn.microsoft.com/en-us/training/paths/describe-concepts-of-security-compliance-identity/)** — Microsoft Learn 🇺🇸🇧🇷 · o treinamento é gratuito, o exame SC-900 é pago

> ⚠️ Os dois cursos da Cybrary (*Governance Basics* e *Compliance Basics*) que
> antes formavam o Nível 1 desta trilha **saíram do caminho crítico**: desde
> 24/07/2025 a Cybrary liberou apenas o primeiro curso de cada trilha. Eles
> continuam no [catálogo](../CATALOG.md) marcados **`a validar`**.

---

## 🧪 Laboratórios

GRC não tem CTF — tem **artefato**. O "laboratório" aqui é produzir os
documentos que a função produz:

| Artefato | O que treinar |
|---|---|
| **Risk register** | Registrar 15 riscos com probabilidade, impacto, dono e tratamento |
| **Gap analysis** | Avaliar uma empresa fictícia contra os CIS Controls e apresentar em uma página |
| **Política de segurança** | Duas páginas que alguém consiga seguir sem te perguntar nada |
| **Perfil NIST CSF** | Perfil atual × perfil alvo, com as lacunas priorizadas |
| **Relatório de incidente (visão GRC)** | O que a norma exigia, o que falhou, qual controle previne |

### 🛑 Pare de fazer curso aqui

> **Depois do CIS Controls e da LGPD: pare.**
> Não faça um quarto curso de framework. **Escreva uma política de segurança
> de verdade e um risk register de uma empresa fictícia.**
>
> GRC é a área em que o portfólio é mais fácil de montar — e quase ninguém
> monta. Cinco documentos bem escritos valem mais que dez certificados de
> curso gratuito, porque documento é exatamente o que a vaga entrega.

---

## 🛠️ Projeto obrigatório

**Um programa de segurança em miniatura para uma empresa fictícia.**

Invente uma empresa: 80 funcionários, um e-commerce, dados de cartão, dados
pessoais de clientes, nuvem de um provedor só. E produza:

1. **Risk register** com 15 riscos — probabilidade, impacto, dono, tratamento, prazo.
2. **Gap analysis** contra o CIS Controls (só os grupos 1 e 2 — priorize, não cubra tudo).
3. **Perfil NIST CSF 2.0**: atual × alvo, com as cinco lacunas mais críticas.
4. **Uma política de segurança de duas páginas** que uma pessoa não técnica consiga seguir.
5. **Um relatório executivo de uma página** — se você não consegue caber em uma página, você ainda não entendeu o risco.

Publique num repositório com README. **Este projeto é o seu portfólio** e
substitui, com folga, qualquer certificado de curso gratuito.

---

## 🟧 Should — depois do projeto, não antes

- **ISO/IEC 27001** — o outro framework mais pedido em vaga. Estude a estrutura do Anexo A e o ciclo de certificação
- **PCI DSS** — se a empresa lida com cartão
- **Auditoria** — como se prepara evidência e como se conduz entrevista de auditoria
- **Gestão de terceiros** — questionário de fornecedor, risco de cadeia de suprimentos
- **Continuidade de negócios** — BIA, RTO, RPO

---

## 🔬 Deep dive

**Não é caminho crítico.**

- 🟨 **[API Security for PCI Compliance](https://www.apisecuniversity.com/courses/api-security-for-pci-compliance)** — APIsec 🇺🇸 · apesar da palavra *compliance*, o conteúdo é técnico de API. Faça só se você atua com pagamentos
- 🟨 **[OWASP SAMM Fundamentals](https://owaspsamm.thinkific.com/courses/samm)** — maturidade de programa de AppSec. Útil quando você já governa uma área de desenvolvimento
- ⬜ **Privacidade internacional** — GDPR, transferências internacionais

---

## 📈 Próximo nível profissional

```text
GRC Jr.  ──┬──►  GRC pleno / Analista de Risco   (quantificação, comitê)
           ├──►  Encarregado (DPO) / Privacidade  (LGPD, GDPR, titulares)
           ├──►  Auditor de SI                    (ISO 27001, evidência)
           └──►  Security Officer / GRC Manager   (programa, board)
```

O que muda no próximo nível: você deixa de **preencher** o framework e passa a
**decidir** o que a empresa aceita como risco. A habilidade nova é negociar com
área de negócio sem virar o "departamento do não".

---

## ✅ Checkpoint

**Você está pronto para se candidatar a GRC júnior quando…**

- [ ] Escrevo uma política de segurança de duas páginas que alguém consegue seguir
- [ ] Preencho um risk register com probabilidade, impacto, dono e tratamento — e defendo cada nota
- [ ] Mapeio um risco real a um controle específico do CIS **e** a uma função do NIST CSF
- [ ] Explico a diferença entre política, norma, procedimento e controle, com um exemplo de cada
- [ ] Explico as bases legais da LGPD e digo qual se aplica a um caso concreto
- [ ] Faço um gap analysis e apresento o resultado em **uma** página
- [ ] Explico, em linhas gerais, o que é um servidor, uma rede segmentada e uma identidade federada
- [ ] Tenho os cinco artefatos do projeto publicados

---

📌 Achou um recurso gratuito e oficial que deveria estar aqui?
Veja [como contribuir](../CONTRIBUTING.md).
