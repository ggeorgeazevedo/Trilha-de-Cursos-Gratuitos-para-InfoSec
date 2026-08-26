# ☁️ Trilha — Cloud Security

> **Para quem:** quem já cuida de infraestrutura, servidor ou nuvem — e quer proteger o que já opera.
> **Primeira vaga realista:** Analista de Segurança em Nuvem Jr. · Cloud Security Engineer Jr.
> **Tempo:** do zero **10–12 meses** · de infra/nuvem **~4 meses** · de dev **~6 meses**
> **É porta de entrada?** **Só vindo de infraestrutura.** Do zero é caminho longo.

---

## ⚠️ Antes de começar

**1. Escolha UM provedor. Não três.**
AWS, Azure e GCP resolvem os mesmos problemas com nomes diferentes. Aprender os
três ao mesmo tempo é a forma mais rápida de não aprender nenhum. Escolha o que
sua empresa usa — ou, se não tem empresa, o que mais aparece nas vagas da sua
cidade. Depois de dominar um, o segundo leva semanas, não meses.

**2. O assunto nº 1 de segurança em nuvem é identidade, não firewall.**
A maior parte dos incidentes de nuvem é permissão excessiva, chave vazada,
função assumível por quem não devia. Se você vier de redes esperando encontrar
VLAN e ACL, o choque é grande: aqui o perímetro é a política de IAM.

**3. Certificação de nuvem é cara — e o treinamento não é.**
O treinamento do SC-900, das trilhas da AWS e do Google é gratuito. O **exame é
pago**, em todos eles. Este repositório não lista nenhum como "certificação
gratuita", porque não é. Estude de graça, decida sobre o exame depois.

---

## ✅ Pré-requisitos

| Preciso saber | Degrau | Onde consigo |
|---|:--:|---|
| Redes — VPC, sub-rede, rota, DNS, TLS | 3 · operar | [Base Comum · Trilho B](../FOUNDATIONS.md#trilho-b--redes) |
| Linux | 3 · operar | [Base Comum · A.1](../FOUNDATIONS.md#a1--linux--escolha-um-não-faça-os-três) |
| **Um provedor de nuvem** — serviços core | 3 · operar | [Cloud Fundamentals](https://www.eucapacito.com.br/cursos/cloud-fundamentals/) 🇧🇷 + a plataforma escolhida |
| **IAM** — identidade, política, papel, menor privilégio | 5 · internals | [OAuth 2.0 Simplified](https://www.oauth.com/) + a nuvem escolhida |
| Vocabulário de segurança | 2 · usar | [Base Comum · Trilho C](../FOUNDATIONS.md#trilho-c--vocabulário-de-segurança) |

**Não precisa:** pentest · forense · engenharia reversa · SIEM avançado no começo.

---

## 🎯 Conhecimentos CORE

| | Conhecimento | Degrau | Como adquirir |
|:--:|---|:--:|---|
| 🟥 | **Um provedor de nuvem** — computação, rede, storage, identidade | 4 | [Cloud Fundamentals](https://www.eucapacito.com.br/cursos/cloud-fundamentals/) + [AWS Skill Builder](https://skillbuilder.aws/) ou [Google Skills](https://www.skills.google/) ou [Microsoft Learn](https://learn.microsoft.com/en-us/training/browse/?products=azure&subjects=security&resource_type=learning%20path) |
| 🟥 | **IAM em nuvem** — política, papel, federação, menor privilégio | 5 | [Introdução a segurança, conformidade e identidade](https://learn.microsoft.com/en-us/training/paths/describe-concepts-of-security-compliance-identity/) |
| 🟥 | **Modelo de responsabilidade compartilhada** — o que é seu e o que é do provedor | 4 | [Palo Alto — Free Digital Learning](https://learn.paloaltonetworks.com/learn) · procure *Fundamentals of Cloud Security* |
| 🟥 | **Postura e configuração segura** — o que auditar e como corrigir | 4 | [Trivy](https://trivy.dev/docs) + conta própria + [NIST CSF 2.0](https://www.nist.gov/cyberframework) |
| 🟥 | **Logging em nuvem** — o que é registrado, onde e por quanto tempo | 4 | A plataforma escolhida + [Splunk — cursos gratuitos](https://www.splunk.com/en_us/training/free-courses/overview.html) |
| 🟥 | **Infraestrutura como código** — ler, revisar e escanear | 3 | [Trivy](https://trivy.dev/docs) + prática |

---

## 📚 Cursos

### Fundamentos de nuvem

1. **[Cloud Fundamentals, Administration and Solution Architect](https://www.eucapacito.com.br/cursos/cloud-fundamentals/)** — FIAP / EuCapacito 🇧🇷 · certificado
2. Depois, **escolha UM provedor**:

| Se sua nuvem é… | Vá para |
|---|---|
| **Azure / Microsoft 365** ⭐ | [Introdução a segurança, conformidade e identidade](https://learn.microsoft.com/en-us/training/paths/describe-concepts-of-security-compliance-identity/) e as [trilhas de segurança em Azure](https://learn.microsoft.com/en-us/training/browse/?products=azure&subjects=security&resource_type=learning%20path) |
| **AWS** | [AWS Skill Builder](https://skillbuilder.aws/) — procure as trilhas de *Security* |
| **Google Cloud** | [Google Skills](https://www.skills.google/) — o antigo Cloud Skills Boost |

### Segurança aplicada à nuvem

- **[Palo Alto — Free Digital Learning](https://learn.paloaltonetworks.com/learn)** 🇺🇸 · procure *Fundamentals of Cloud Security*, com certificado
- **[API Security in the World of DevSecOps](https://www.apisecuniversity.com/courses/api-security-devsecops)** — APIsec 🇺🇸 · a nuvem é feita de APIs
- **[NIST Cybersecurity Framework 2.0](https://www.nist.gov/cyberframework)** 📖 · a linguagem em que você vai reportar postura

### Containers — quando sua nuvem tiver

- **[Introduction to Kubernetes (LFS158)](https://training.linuxfoundation.org/training/introduction-to-kubernetes/)** — Linux Foundation 🇺🇸
- **[OWASP Kubernetes Top 10](https://owasp.org/www-project-kubernetes-top-ten/)** 📖

> ⚠️ Os cursos da Cybrary que apareciam nesta trilha saíram do caminho crítico —
> desde 24/07/2025 a gratuidade deles é incerta. Continuam no
> [catálogo](../CATALOG.md) marcados **`a validar`**.

---

## 🧪 Laboratórios

| Lab | O que treinar |
|---|---|
| **Conta gratuita do seu provedor** | Configure errado de propósito, detecte, corrija |
| [Kubernetes Goat](https://madhuakula.com/kubernetes-goat/) | Ataque e defesa de cluster, isolado |
| [Trivy](https://trivy.dev/docs) | Escanear imagem, dependência e Terraform |
| [TryHackMe](https://tryhackme.com/hacktivities) | Salas de nuvem e de fundamentos |

### 🛑 Pare de fazer curso aqui

> **Depois dos fundamentos de UM provedor: pare.**
> Abra uma conta gratuita, **configure errado de propósito** — bucket público,
> papel com permissão excessiva, chave no repositório — rode uma ferramenta de
> postura, corrija e documente.
>
> Segurança em nuvem se aprende quebrando a própria conta, não assistindo à
> aula sobre a conta dos outros.

---

## 🛠️ Projeto obrigatório

**Uma conta de nuvem auditada, com relatório.**

1. Suba uma arquitetura pequena mas real: uma aplicação, um banco, um storage, uma identidade.
2. **Introduza cinco erros clássicos**: storage público, papel com `*` na política, chave estática no código, log desligado, rede aberta.
3. Escaneie com [Trivy](https://trivy.dev/docs) (IaC e imagem) e com a ferramenta de postura do próprio provedor.
4. **Corrija todos**, e escreva no README por que a correção resolve.
5. Produza um **relatório de postura de uma página**, mapeando cada achado a uma função do [NIST CSF 2.0](https://www.nist.gov/cyberframework).

---

## 🟧 Should — depois do projeto, não antes

- **Terraform e IaC** a fundo — revisar plano antes de aplicar
- **Containers e Kubernetes** — [LFS158](https://training.linuxfoundation.org/training/introduction-to-kubernetes/) e [Kubernetes Goat](https://madhuakula.com/kubernetes-goat/)
- **Detecção em nuvem** — [Sigma](https://github.com/SigmaHQ/sigma) e os logs do provedor
- **AppSec** — [trilha de AppSec](appsec.md); toda nuvem é API
- **Segundo provedor** — só depois de dominar o primeiro

---

## 🔬 Deep dive

**Não é caminho crítico.**

- 🟨 **[DevSecOps](devsecops.md)** — a evolução natural, e a de barra mais alta
- 🟨 **[IAM](iam.md)** — se identidade for a parte que você mais gostou
- 🟨 **[Fundamentals of Cybersecurity Architecture](https://app.cybrary.it/browse/course/fundamentals-of-cybersecurity-architecture)** — Cybrary 🇺🇸 *(gratuidade a validar)*
- ⬜ **Multi-cloud e CNAPP** — depois da primeira vaga

---

## 📈 Próximo nível profissional

```text
Cloud Sec Jr.  ──┬──►  Cloud Security Engineer   (arquitetura, guardrails)
                 ├──►  DevSecOps                 (pipeline, IaC, política)
                 ├──►  IAM / Identidade          (federação, PAM)
                 └──►  Security Architect        (desenho, múltiplos domínios)
```

---

## ✅ Checkpoint

**Você está pronto para se candidatar quando…**

- [ ] Explico o modelo de responsabilidade compartilhada com um exemplo concreto de cada lado
- [ ] Leio uma política de IAM e digo exatamente o que ela permite — inclusive o que ela permite sem querer
- [ ] Configuro rede, storage e identidade do meu provedor sem tutorial
- [ ] Encontro cinco configurações inseguras numa conta e priorizo a correção
- [ ] Sei o que é registrado por padrão, o que não é, e como ligar o que falta
- [ ] Leio um arquivo Terraform e aponto o risco antes de ele ser aplicado
- [ ] Mapeio meus achados a uma função do NIST CSF e reporto em uma página
- [ ] Tenho a conta auditada e o relatório publicados
