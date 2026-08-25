# 📇 Fichas detalhadas de cursos

Ficha é o aprofundamento de um recurso: carga horária, pré-requisitos,
competências e tecnologias — o que não cabe numa linha de tabela.

## Regra: ficha é obrigatória só para item do núcleo

O [catálogo](../CATALOG.md) tem 160+ recursos. Escrever ficha para todos é
trabalho que nunca termina e que ninguém lê. A regra deste repositório é:

> **Todo recurso citado como 🟥 Must em alguma [trilha](../paths/) precisa de ficha.
> Os demais são opcionais.**

Assim, oito a doze fichas cobrem o caminho crítico inteiro — que é onde o
detalhe realmente importa para quem está decidindo o que fazer a seguir.

Os campos rápidos (idioma, nível, tipo, certificado, carga, data de validação)
ficam em [`../data/courses.yml`](../data/courses.yml) e aparecem
automaticamente no [catálogo](../CATALOG.md). **A ficha não repete esses campos
— ela os aprofunda.**

## 🧾 Modelo

```markdown
# Nome do Curso

- **Fornecedor:**
- **Link oficial:**
- **id no catálogo:**          # o mesmo id de data/courses.yml
- **Carga horária:**           # deixe vazio se não puder confirmar
- **Última validação:** AAAA-MM-DD

## Descrição
<!-- 2-3 frases. -->

## Pré-requisitos
<!-- Com o degrau de PREREQUISITES.md quando fizer sentido. -->

## Competências desenvolvidas
<!-- O que a pessoa sai sabendo FAZER. -->

## Em quais trilhas aparece
<!-- E com que peso: Must / Should / Nice. -->

## Tecnologias abordadas
## Tags
```

> ⚠️ **Não invente dados.** Se não tiver certeza de um campo, deixe em branco.
> É melhor um campo vazio do que uma informação errada — foi exatamente uma
> informação desatualizada que fez este repositório recomendar por meses uma
> certificação que já tinha deixado de ser gratuita.

## Fichas disponíveis

**Núcleo (obrigatórias)**

- [Conceitos Básicos de Redes — Cisco](cisco-networking-basics.md)
- [Linux 100: Fundamentals — TCM Security](tcm-linux-100.md)
- [OverTheWire — Bandit](overthewire-bandit.md)
- [Introdução à Cibersegurança — Cisco](cisco-intro-ciberseguranca.md)
- [Active Directory Domain Services — Microsoft Learn](mslearn-active-directory.md)
- [Cyber Security 101 — TryHackMe](tryhackme-cyber-security-101.md)
- [Blue Team Junior Analyst (BTJA) — Centri](btja-blue-team-junior-analyst.md)
- [Developing Secure Software (LFD121) — OpenSSF](developing-secure-software-lfd121.md)
- [Cyber Threat Intelligence 101 — arcX](arcx-cti-101.md)
