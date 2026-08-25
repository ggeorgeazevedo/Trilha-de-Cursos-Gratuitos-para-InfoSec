# Active Directory Domain Services

- **Fornecedor:** Microsoft Learn
- **Link oficial:** https://learn.microsoft.com/en-us/training/paths/active-directory-domain-services/
- **id no catálogo:** `mslearn-adds`
- **Carga horária:** 5 módulos
- **Última validação:** 2026-08-25

## Descrição

Trilha oficial e gratuita da Microsoft sobre Active Directory Domain Services.
Cinco módulos: introdução ao AD DS, controladores de domínio e papéis FSMO,
objetos de política de grupo (GPO), recursos avançados e serviços de certificado.

## Por que este item existe no núcleo

**Active Directory era a maior lacuna deste repositório.** A maioria absoluta
dos alertas que um SOC tria é Windows, AD e EDR; o pentest interno é, em boa
parte, AD. Um roadmap que só ensina Linux prepara a pessoa para um trabalho
diferente do que existe nas vagas.

## Pré-requisitos

Noção de rede (degrau 2) e de sistema operacional. Leitura em inglês.
Nível declarado pela Microsoft: intermediário.

## Competências desenvolvidas

Explicar o que é um domínio, uma floresta e uma unidade organizacional; entender
autenticação Kerberos e o papel de um ticket; ler e interpretar uma GPO;
reconhecer onde o AD guarda o que um investigador vai procurar.

## Em quais trilhas aparece

| Trilha | Peso |
|---|---|
| [Base Comum](../FOUNDATIONS.md) | 🟥 núcleo — item 6 dos 8 |
| [SOC](../paths/soc.md) | 🟥 Must (degrau 4) |
| [Pentest](../paths/pentest.md) | 🟥 Must (degrau 4) |
| [DFIR](../paths/dfir.md) | 🟥 Must (degrau 5) |
| [IAM](../paths/iam.md) | 🟥 Must (degrau 4) |
| [AppSec](../paths/appsec.md) | 🟨 Nice (degrau 1) |

## Complementos práticos

[GOAD — Game of Active Directory](https://github.com/Orange-Cyberdefense/GOAD)
para laboratório (comece pelo MINILAB, 2 VMs) ·
[Sysinternals](https://learn.microsoft.com/en-us/sysinternals/) para observar
uma máquina Windows por dentro ·
[Windows Fundamentals](https://app.letsdefend.io/training/lessons/windows-fundamentals)
para o recorte defensivo.

## Tecnologias abordadas

Active Directory, Kerberos, LDAP, GPO, FSMO, AD CS, Windows Server.

## Tags

windows, active-directory, kerberos, gpo, core, soc, dfir, pentest
