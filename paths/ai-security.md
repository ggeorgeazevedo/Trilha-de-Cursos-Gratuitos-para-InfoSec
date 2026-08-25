# 🤖 Trilha — AI e LLM Security

> **Para quem:** quem **já** trabalha com AppSec ou desenvolvimento e quer a camada nova.
> **Primeira vaga realista:** normalmente não é uma vaga própria — é um diferencial dentro de AppSec, Product Security ou DevSecOps.
> **Tempo:** [AppSec](appsec.md) + **~3 meses**
> **É porta de entrada?** **Não.** É AppSec com um vetor a mais.

---

## ⚠️ Antes de começar

**1. Sem AppSec, isto vira folclore.**
Prompt injection é *injection*. Se você não entende injeção clássica —
concatenação de entrada não confiável com instrução — você vai decorar nomes de
ataque sem entender por que funcionam, e não vai conseguir propor mitigação que
sobreviva à próxima versão do modelo. **Faça [AppSec](appsec.md) primeiro.**
Não é conselho de prudência: é a ordem de dependência.

**2. Quase todo "incidente de IA" é um incidente de aplicação com IA no meio.**
Vazamento de dados via RAG mal isolado é falha de autorização. Agente que executa
ação destrutiva é falha de menor privilégio. Chave de API no prompt é gestão de
segredo. O vetor é novo; a classe de falha, quase nunca. Isso é uma boa notícia:
o que você já sabe transfere.

**3. O campo muda rápido — aprenda o modelo mental, não a lista.**
Qualquer lista de ataques a LLM envelhece em meses. O que não envelhece é a
pergunta: *onde entra dado não confiável, o que esse dado consegue influenciar, e
qual o alcance da ação resultante?* Guarde a pergunta, não a lista.

---

## ✅ Pré-requisitos

| Preciso saber | Degrau | Onde consigo |
|---|:--:|---|
| **AppSec** — o pré-requisito real | 5 · quebrar | [trilha de AppSec](appsec.md) |
| **APIs** — autenticação, autorização, limites | 4 · endurecer | [API Security Fundamentals](https://www.apisecuniversity.com/courses/api-security-fundamentals) |
| **Programar** | 3 · operar | [AppSec · base de desenvolvimento](appsec.md#base-de-desenvolvimento--se-você-ainda-não-programa) |
| Noção de como um LLM funciona | 2 · usar | [AI 100: Fundamentals](https://tcm-sec.com/academy/ai-100-fundamentals/) |
| **Autorização e isolamento de dados** | 4 · endurecer | [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/) |

**Não precisa:** treinar modelo · matemática de machine learning · GPU.

---

## 🎯 Conhecimentos CORE

| | Conhecimento | Degrau | Como adquirir |
|:--:|---|:--:|---|
| 🟥 | **AppSec** — a trilha inteira é pré-requisito | 5 | [trilha de AppSec](appsec.md) |
| 🟥 | **Prompt injection** — direta e indireta | 4 | [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/) |
| 🟥 | **Tratamento de saída** — o que a saída do modelo pode acionar | 4 | [Secure Code Game](https://github.com/skills/secure-code-game) |
| 🟥 | **Agência excessiva** — o que o agente pode fazer sem perguntar | 4 | [Building Security into AI](https://www.apisecuniversity.com/courses/building-security-into-ai) |
| 🟥 | **Isolamento em RAG** — dado de um tenant não vaza para outro | 4 | [Securing LLM & NLP APIs](https://www.apisecuniversity.com/courses/securing-llm-nlp-apis) |
| 🟥 | **Segurança de APIs de IA e MCP** | 4 | [MCP Security Fundamentals](https://www.apisecuniversity.com/courses/mcp-security-fundamentals) |

---

## 📚 Cursos

### Base — se você ainda não fez AppSec

➡️ **[Trilha de AppSec](appsec.md).** Volte aqui depois. Sério.

### Fundamentos de IA para quem vem de segurança

- **[AI 100: Fundamentals](https://tcm-sec.com/academy/ai-100-fundamentals/)** — TCM Security 🇺🇸 · certificado

### Riscos de LLM — o núcleo

1. **[OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/)** — OWASP GenAI 🇺🇸 📖
2. **[Building Security into AI](https://www.apisecuniversity.com/courses/building-security-into-ai)** — APIsec 🇺🇸 · certificado
3. **[Secure Code Game](https://github.com/skills/secure-code-game)** — GitHub 🇺🇸 🧪 · tem temporadas de **LLM Security** e **Agentic AI**

### RAG, APIs e agentes

1. **[Securing LLM & NLP APIs](https://www.apisecuniversity.com/courses/securing-llm-nlp-apis)** — APIsec 🇺🇸
2. **[MCP Security Fundamentals](https://www.apisecuniversity.com/courses/mcp-security-fundamentals)** — APIsec 🇺🇸
3. **[API Security Fundamentals](https://www.apisecuniversity.com/courses/api-security-fundamentals)** — APIsec 🇺🇸

### Referências permanentes

- **[OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/)** 📖
- **[OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/)** 📖 · autorização e sessão continuam valendo, com ou sem modelo

---

## 🧪 Laboratórios

| Lab | O que treinar |
|---|---|
| [Secure Code Game](https://github.com/skills/secure-code-game) | Temporadas de LLM e Agentic AI, direto no navegador |
| **Seu próprio agente** | Construa um agente com ferramentas e tente fazê-lo agir contra o dono |
| [Web Security Academy](https://portswigger.net/web-security) | A base: sem injection clássica, prompt injection não faz sentido |
| [OWASP Juice Shop](https://owasp.org/www-project-juice-shop/) | O contexto de aplicação em que o LLM vai viver |

### 🛑 Pare de fazer curso aqui

> **Depois do OWASP Top 10 for LLM: pare.**
> Construa uma aplicação com LLM — RAG sobre documentos, com autenticação — e
> **ataque a sua própria aplicação**: injeção indireta pelo documento, vazamento
> entre usuários, ação não autorizada via ferramenta.
>
> A área é nova demais para ter curso definitivo. Quem constrói e quebra a
> própria aplicação está seis meses à frente de quem só assiste.

---

## 🛠️ Projeto obrigatório

**Uma aplicação com LLM que você atacou e corrigiu.**

1. **Construa** um RAG multiusuário: cada pessoa vê só os próprios documentos, e um agente com pelo menos uma ferramenta que altera estado.
2. **Injeção indireta**: coloque instrução maliciosa dentro de um documento e faça o modelo obedecê-la.
3. **Vazamento entre tenants**: faça o usuário A recuperar conteúdo do usuário B.
4. **Agência excessiva**: faça o agente executar uma ação destrutiva sem confirmação.
5. **Corrija as três** — e explique no README por que a correção é estrutural e não um filtro de palavra.
6. **Threat model** da aplicação no [OWASP Threat Dragon](https://owasp.org/www-project-threat-dragon/), marcando onde entra dado não confiável.

O item 5 é o coração: mitigação de prompt injection por lista de palavras
proibidas não sobrevive a nada. Isolamento, menor privilégio e confirmação humana, sim.

---

## 🟧 Should — depois do projeto, não antes

- **[DevSecOps](devsecops.md)** — cadeia de suprimentos de modelo, dependência, artefato
- **Avaliação e red teaming de modelo** — testes automatizados de comportamento
- **Privacidade** — [LGPD](https://www.escolavirtual.gov.br/curso/603) aplicada a dado que entra em prompt e em treinamento
- **[IAM](iam.md)** — agente é uma identidade, e precisa de menor privilégio como qualquer outra

---

## 🔬 Deep dive

**Não é caminho crítico.**

- 🟨 **[Start Left: API SecDevOps](https://www.apisecuniversity.com/courses/start-left-api-secdevops)** — APIsec 🇺🇸
- 🟨 **[Securing API Servers](https://www.apisecuniversity.com/courses/securing-api-servers)** — APIsec 🇺🇸
- ⬜ **Segurança do modelo em si** — envenenamento de treino, extração, inversão. Área de pesquisa
- ⬜ **[Malware e RE](malware-re.md)** — para análise de artefato de modelo

---

## 📈 Próximo nível profissional

```text
AppSec + IA  ──┬──►  AI Security Engineer   (produto com IA, ponta a ponta)
               ├──►  Product Security       (a IA é só mais uma superfície)
               ├──►  AI Red Team            (avaliação adversarial de modelo)
               └──►  Governança de IA       (política, risco, regulação)
```

---

## ✅ Checkpoint

**Você está pronto para atuar com segurança de IA quando…**

- [ ] Explico prompt injection **indireta** e por que ela é pior que a direta
- [ ] Aponto, numa arquitetura, todos os pontos em que entra dado não confiável
- [ ] Explico por que filtro de palavra não resolve prompt injection
- [ ] Desenho isolamento de dados num RAG multiusuário e digo onde ele quebra
- [ ] Defino o menor privilégio das ferramentas de um agente e justifico cada uma
- [ ] Relaciono cada item do OWASP Top 10 for LLM a uma classe clássica de falha
- [ ] Fiz threat model de uma aplicação com LLM
- [ ] Tenho a aplicação atacada e corrigida publicada
