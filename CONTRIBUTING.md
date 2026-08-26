# 🤝 Como contribuir

Obrigado por ajudar. Este projeto tem duas atividades muito diferentes, e
separá-las é o que permite que ele cresça sem virar uma lista impossível de
navegar:

| | O quê | Barreira |
|---|---|---|
| **Catálogo** | Adicionar, corrigir e revalidar recursos | **Baixa.** PR de qualquer pessoa é bem-vindo |
| **Curadoria** | Decidir o que entra numa trilha e com que peso | **Alta.** Revisão do mantenedor, com justificativa |

Adicionar um recurso ao catálogo é fácil. Colocá-lo no caminho crítico de uma
trilha é uma decisão pedagógica, e ela custa o tempo de estudo de outra pessoa.

---

## 🥇 A contribuição mais valiosa

**Avisar que um recurso deixou de ser gratuito.**
➡️ [Abrir issue "curso virou pago"](https://github.com/ggeorgeazevedo/Trilha-de-Cursos-Gratuitos-para-InfoSec/issues/new?template=curso-virou-pago.yml)

Um link que responde HTTP 200 não prova nada sobre gratuidade. Foi exatamente
assim que este repositório recomendou por meses uma certificação que já tinha
deixado de ser grátis. **Nenhuma automação pega isso** — nem o link check, nem o vigia de
redirecionamento. Você pega.

---

## ✅ Critérios de inclusão

Um recurso só entra se for:

- **Oficial** — do provedor ou autor original, não reupload.
- **Gratuito** — 100 % gratuito, *audit* (grátis sem certificado) ou *freemium*
  com conteúdo relevante grátis. Deixe o tipo explícito.
- **Atualizado e mantido** — nada obsoleto ou abandonado.
- **Acessível por link direto** — a página **do recurso**, não a home do
  fornecedor e não uma busca. Se o leitor precisa procurar dentro do site, o
  link não é acionável.
- **De boa reputação** — reconhecido pela comunidade ou por especialistas.

## 🚫 Critérios de exclusão

- Cursos **pagos**, ou com certificado pago obrigatório, apresentados como gratuitos.
- **Pirataria**, reuploads ou material sem autorização do autor.
- **Links quebrados** ou recursos descontinuados.
- Spam, baixa qualidade ou autopromoção sem valor real.
- **Redundância sem ganho.** O catálogo já tem doze cursos de introdução à
  segurança e sete de Python básico. Um décimo terceiro só entra se for
  claramente melhor que algum dos existentes — e, nesse caso, diga qual ele
  substitui.

---

## 🛠️ Como adicionar um recurso

O catálogo é **gerado**. Você edita o YAML, nunca o markdown.

1. Adicione a entrada em **[`data/courses.yml`](data/courses.yml)** — o formato
   está documentado no cabeçalho do próprio arquivo.
2. Rode o gerador:
   ```bash
   pip install pyyaml
   python3 scripts/build_catalog.py
   ```
3. Rode a verificação de consistência:
   ```bash
   python3 scripts/check_consistency.py
   ```
4. Faça commit do YAML **e** do `CATALOG.md` gerado.

> ⚠️ **Nunca edite `CATALOG.md` à mão.** O CI compara o arquivo com o que o
> gerador produz e reprova se estiverem diferentes.

### O campo `validado` é o mais importante

`validado` **não** é a data em que o link respondeu. É a data em que uma pessoa
**confirmou na fonte oficial que o recurso continua gratuito** — de preferência
em aba anônima. Se você não fez isso, não mude a data.

Se a gratuidade estiver em dúvida, use `status: a_validar`. Um recurso nesse
estado aparece no catálogo com aviso e **o CI proíbe que ele seja citado como
🟥 Must em qualquer trilha**.

---

## 🗺️ Como propor uma mudança de trilha

Trilhas ficam em [`paths/`](paths/) e seguem o
[template obrigatório](paths/_template.md). Um PR de trilha precisa de:

- **as 10 seções do template**, todas presentes (o CI verifica);
- **no máximo 6 itens 🟥 Must** (o CI verifica). Se você não consegue caber em
  seis, a trilha não está definida — não é o limite que está errado;
- **todo pré-requisito com link.** Nunca escreva *"requer base de X"* sem dizer
  onde conseguir X;
- **a seção "Antes de começar" preenchida** com três coisas desconfortáveis e
  verdadeiras. Se você não consegue escrever três, você não conhece a trilha o
  bastante para editá-la;
- **um projeto obrigatório** — uma entrega pública, não "se der tempo";
- **um checkpoint com competências demonstráveis.** Nunca "concluí o curso X".

### A regra dos pesos

Peso não é propriedade do curso — é propriedade da relação **curso × carreira**.
A PortSwigger é 🟥 Must para AppSec, 🟨 Nice para SOC e ⬜ irrelevante para GRC.
Por isso o peso mora na trilha, e nunca no catálogo.

| | Significa |
|:--:|---|
| 🟥 **Must** | Sem isso não dá para executar a função. Máximo 6 |
| 🟧 **Should** | Dá para começar sem, mas trava em ~6 meses |
| 🟨 **Nice** | Melhora, não bloqueia |
| ⬜ **Specialist** | Só para quem já escolheu o sub-nicho. Explicitamente: *não faça agora* |

---

## 🎨 Padrões de escrita

- **Markdown:** GitHub Flavored Markdown.
- **Diga o que NÃO fazer.** Toda seção que oferece mais de uma opção equivalente
  precisa de um bloco *"escolha UM"* com um padrão marcado ⭐. Uma lista de
  opções sem critério de desempate é o principal gerador de paralisia — e foi o
  problema que motivou a reestruturação deste repositório.
- **Seja honesto com tempo.** Estimativas são de meio período (~10–15 h/semana)
  e medem *tempo até estar pronto para se candidatar*, não soma de carga horária
  de curso. Um número desconfortável e verdadeiro vale mais que um confortável e
  falso.
- **Prefira competência a conclusão.** *"Rodo Nmap e explico por que escolhi
  cada flag"* é verificável. *"Sei usar Nmap"* não é.
- **Não invente dados.** Campo vazio é melhor que campo errado.

---

## 🔎 O que o CI verifica

| Workflow | Pergunta que ele responde |
|---|---|
| `link-check` | **A URL ainda existe?** Só isso. Aceita 302, 307, 403 e 429 de propósito: redirecionar por idioma e bloquear runner de CI é comportamento normal, e reprovar neles gera falso positivo em massa |
| `redirect-watch` | **Algum recurso mudou de domínio?** Compara o host final com o de origem — é o sinal real de rebranding. Informativo, roda semanalmente, nunca reprova PR |
| `consistency` | `CATALOG.md` está em dia com o YAML? Toda trilha cita recursos que existem no catálogo? Alguma trilha passou de 6 Must? Alguma trilha depende de um recurso `a_validar`? |

Toda contribuição passa por revisão. Seja gentil, específico e cite a fonte
oficial. 💜
