# 🔑 Trilha — IAM e Identidade

> **Para quem:** quem vem de infraestrutura, Active Directory, suporte ou desenvolvimento — e quer a área onde o perímetro moderno realmente está.
> **Primeira vaga realista:** Analista de IAM Jr. · Analista de Acessos
> **Tempo:** do zero **8–10 meses** · de infra/AD **~4 meses** · de dev **~5 meses**
> **É porta de entrada?** **Vindo de infra ou suporte, sim.** Tem vaga júnior real e pouca concorrência.

---

## ⚠️ Antes de começar

**1. O pré-requisito de IAM é protocolo e diretório — não rede.**
Muitos roadmaps listam "redes" como base de IAM. O trabalho real é OAuth 2.0,
OpenID Connect, SAML, Active Directory, Entra ID e ciclo de vida de identidade.
Redes é útil no degrau *conhecer*. Se você estudar roteamento esperando entrar
em IAM, vai estudar a coisa errada por três meses.

**2. Metade do trabalho é processo, não tecnologia.**
Provisionamento, revisão de acesso, desligamento, segregação de funções,
certificação periódica. É uma área de fronteira entre técnica e governança — e é
por isso que quem vem de suporte ou de auditoria costuma se dar bem aqui.

**3. É a área onde o erro é mais silencioso.**
Um firewall mal configurado dá erro. Uma permissão excessiva funciona
perfeitamente — até o dia do incidente. Ninguém abre chamado dizendo "tenho
acesso demais". Isso muda como você trabalha: você tem que **procurar** o
problema, porque ele não te procura.

---

## ✅ Pré-requisitos

| Preciso saber | Degrau | Onde consigo |
|---|:--:|---|
| **Autenticação × autorização** — a distinção, com exemplos | 4 · endurecer | [Base Comum · Trilho C](../FOUNDATIONS.md#trilho-c--vocabulário-de-segurança) |
| **Diretórios** — Active Directory, Entra ID, LDAP | 4 · endurecer | [Active Directory Domain Services](https://learn.microsoft.com/en-us/training/paths/active-directory-domain-services/) |
| Noção de aplicação web — sessão, cookie, token | 3 · operar | [Base Comum · B.2](../FOUNDATIONS.md#b2--http--preste-atenção-especial-aqui) |
| Vocabulário de segurança | 2 · usar | [Base Comum · Trilho C](../FOUNDATIONS.md#trilho-c--vocabulário-de-segurança) |
| Redes | 1 · conhecer | [Base Comum · Trilho B](../FOUNDATIONS.md#trilho-b--redes) |

**Não precisa:** programar · pentest · forense · SIEM · Kubernetes.

---

## 🎯 Conhecimentos CORE

| | Conhecimento | Degrau | Como adquirir |
|:--:|---|:--:|---|
| 🟥 | **OAuth 2.0 e OpenID Connect** — fluxos, tokens, escopos | 5 | [OAuth 2.0 Simplified](https://www.oauth.com/) |
| 🟥 | **Active Directory / Entra ID** — objetos, grupos, GPO, federação | 4 | [Active Directory Domain Services](https://learn.microsoft.com/en-us/training/paths/active-directory-domain-services/) |
| 🟥 | **Zero Trust e menor privilégio** — na prática, não no slide | 4 | [Introdução a segurança, conformidade e identidade](https://learn.microsoft.com/en-us/training/paths/describe-concepts-of-security-compliance-identity/) |
| 🟥 | **Autenticação de APIs** — onde a maioria dos bugs mora | 4 | [API Authentication Best Practices](https://www.apisecuniversity.com/courses/api-authentication) |
| 🟥 | **Controle de acesso quebrado** — reconhecer e corrigir | 4 | [OWASP Top 10](https://owasp.org/www-project-top-ten/) + [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/) |
| 🟥 | **Ciclo de vida de identidade** — entrada, mudança, saída, revisão | 4 | Prática — ver *Projeto obrigatório* |

---

## 📚 Cursos

### Protocolos — o núcleo

1. **[OAuth 2.0 Simplified](https://www.oauth.com/)** — Aaron Parecki / Okta 🇺🇸 📖
   Livro online completo e gratuito. É *a* referência de OAuth 2.0.
2. **[API Authentication Best Practices](https://www.apisecuniversity.com/courses/api-authentication)** — APIsec 🇺🇸 · certificado

### Diretórios e nuvem

1. **[Active Directory Domain Services](https://learn.microsoft.com/en-us/training/paths/active-directory-domain-services/)** — Microsoft Learn 🇺🇸 · 5 módulos
2. **[Introdução a conceitos de segurança, conformidade e identidade](https://learn.microsoft.com/en-us/training/paths/describe-concepts-of-security-compliance-identity/)** — Microsoft Learn 🇺🇸🇧🇷
   Treinamento gratuito; o [exame SC-900](https://learn.microsoft.com/en-us/credentials/certifications/security-compliance-and-identity-fundamentals/) é pago.

### Aplicação — onde o controle de acesso quebra

- **[OWASP Top 10](https://owasp.org/www-project-top-ten/)** 📖 · foco em *Broken Access Control* e falhas de autenticação
- **[OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/)** 📖 · use os capítulos de autenticação e sessão como checklist
- **[Web Security Academy](https://portswigger.net/web-security)** — PortSwigger 🇺🇸 · os labs de autenticação, OAuth e controle de acesso

### Governança de acesso

- **[Introdução ao CIS Controls](https://www.escolavirtual.gov.br/curso/1153)** — ENAP 🇧🇷 · os controles 5 e 6 são exatamente IAM
- **[NIST Cybersecurity Framework 2.0](https://www.nist.gov/cyberframework)** 📖 · a função *Proteger*

---

## 🧪 Laboratórios

| Lab | O que treinar |
|---|---|
| [Web Security Academy — labs](https://portswigger.net/web-security/all-labs) | Autenticação, OAuth, controle de acesso, JWT |
| [GOAD](https://github.com/Orange-Cyberdefense/GOAD) | Ver como uma delegação mal feita vira comprometimento de domínio |
| **Tenant gratuito de nuvem** | Criar papéis, federar, aplicar acesso condicional |
| [Kubernetes Goat](https://madhuakula.com/kubernetes-goat/) | RBAC de cluster, se sua empresa tiver Kubernetes |

### 🛑 Pare de fazer curso aqui

> **Depois do OAuth 2.0 Simplified e do curso de AD: pare.**
> Suba um tenant gratuito, **desenhe um fluxo de autenticação de ponta a ponta**
> e depois quebre-o nos labs de OAuth da PortSwigger.
>
> IAM é uma área em que ler o protocolo não basta: você só entende os riscos
> depois de ver um `redirect_uri` mal validado funcionando contra você.

---

## 🛠️ Projeto obrigatório

**Um desenho de identidade completo, documentado.**

1. **Diagrame um fluxo OAuth 2.0 / OIDC** ponta a ponta para uma aplicação fictícia, com todos os parâmetros e o que cada um protege.
2. **Aponte três formas de quebrá-lo** — `redirect_uri`, `state`, escopo excessivo — e a mitigação de cada uma.
3. **Modele o ciclo de vida de identidade**: admissão, mudança de área, afastamento, desligamento. Diga o que dispara cada evento e em quanto tempo.
4. **Uma matriz de segregação de funções**: quais combinações de acesso não podem coexistir, e por quê.
5. **Um processo de revisão de acesso**: quem revisa, com que frequência, o que acontece com o que não for aprovado.
6. Publique com README explicando as decisões.

---

## 🟧 Should — depois do projeto, não antes

- **SAML** — ainda onipresente em ambiente corporativo
- **PAM** — acesso privilegiado, cofre de senha, sessão gravada
- **MFA resistente a phishing** — FIDO2, passkeys
- **[Cloud Security](cloud-security.md)** — IAM é o domínio nº 1 de incidentes em nuvem
- **[AppSec](appsec.md)** — para entender o lado do código

---

## 🔬 Deep dive

**Não é caminho crítico.**

- 🟨 **[Securing API Servers](https://www.apisecuniversity.com/courses/securing-api-servers)** — APIsec 🇺🇸
- 🟨 **Criptografia aplicada** — [Crypto 101](https://www.crypto101.io/), para entender assinatura de token
- ⬜ **Identidade descentralizada** — área nova, sem mercado júnior

---

## 📈 Próximo nível profissional

```text
IAM Jr.  ──┬──►  IAM Engineer            (automação, provisionamento, IGA)
           ├──►  Cloud Security          (identidade é o perímetro)
           ├──►  GRC / acesso            (certificação, SoD, auditoria)
           └──►  Security Architect      (Zero Trust ponta a ponta)
```

---

## ✅ Checkpoint

**Você está pronto para se candidatar quando…**

- [ ] Desenho um fluxo OAuth 2.0 no quadro e explico o papel de cada parâmetro
- [ ] Digo o que o `state` protege e o que acontece se ele faltar
- [ ] Explico a diferença entre OAuth, OIDC e SAML, e quando usar cada um
- [ ] Explico a autenticação Kerberos num domínio e o que é delegação
- [ ] Encontro uma falha de controle de acesso numa aplicação e mostro onde corrigir
- [ ] Desenho um processo de desligamento que revoga tudo em menos de 24 h
- [ ] Explico menor privilégio com um exemplo em que ele é inconveniente — e defendo mesmo assim
- [ ] Tenho o projeto de desenho de identidade publicado
