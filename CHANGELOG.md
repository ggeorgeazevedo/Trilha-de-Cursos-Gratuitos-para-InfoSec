# 📓 Changelog

Todas as mudanças relevantes deste projeto são documentadas aqui.
O formato segue [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/).

## [2.0.2] — 2026-08-26

### Corrigido

- **Três fornecedores mudaram de endereço em definitivo (301)** — descobertos
  no relatório de redirecionamento do próprio lychee:
  `www.mobilehackinglab.com` → `academy.mobilehackinglab.com` (5 cursos),
  `solyd.com.br/treinamentos/` → `solyd.com.br/cursos/` (2 cursos),
  `learn.paloaltonetworks.com/` → `/learn`.
- **APIsec University, Trivy e HackerOne NÃO foram alterados de propósito.**
  Eles respondem 302/307, que é redirecionamento **temporário** — reescrever a
  URL canônica por causa de um sinal temporário quebra o link se o fornecedor
  voltar atrás.

### Alterado

- **O `link-check` deixou de reprovar pull request.** Na execução #14 ele
  verificou 1016 links, 1014 passaram, e o PR ficou vermelho porque
  `escolavirtual.gov.br` devolveu 504 naquele minuto. Com 278 URLs de terceiros
  isso vai acontecer sempre, e um CI que se aprende a ignorar é pior que CI
  nenhum. Agora ele **reporta no PR** e **reprova na execução semanal**, onde
  um link morto persistente merece atenção e um 504 aleatório já se resolveu.
  O gate determinístico de PR passa a ser o workflow *Consistência*.
- Mais tolerância a lentidão: `--max-retries 3 --timeout 45 --retry-wait-time 5`.
- O relatório ganhou um resumo explicando **como lê-lo** — sobretudo a
  diferença entre 301 e 302, que é o que separa rebranding de ruído.

### Removido

- **`redirect-watch.yml` e `scripts/check_redirects.py`**, adicionados na 2.0.1.
  O lychee já reporta os redirecionamentos, com domínio de origem e de destino,
  sem código adicional. O script era código de rede não testado duplicando uma
  função que a ferramenta já tinha — a versão 2.0.1 acrescentou complexidade
  em vez de ler direito o relatório que já existia.

---

## [2.0.1] — 2026-08-25

### Corrigido

- **`link-check` voltou a aceitar 302, 307, 403 e 429.** A versão 2.0.0 tinha
  apertado a lista para `200,206,301,308` com a intenção de detectar
  rebranding — mas código HTTP não distingue "mudou de dono" de "redirecionou
  por idioma". Cisco, Microsoft Learn e LetsDefend redirecionam por locale ou
  login; PortSwigger e TCM devolvem 403 para runner de CI. O resultado foram
  dezenas de falsos positivos, que é pior que não ter verificação: ensina o
  mantenedor a ignorar o badge.

### Adicionado

- **`redirect-watch`** — o verificador certo para o problema que o `--accept`
  apertado tentava resolver. Compara o **host final** com o host de origem, que
  é o sinal real de rebranding (`securityblue.team -> centri.org`,
  `cloudskillsboost.google -> skills.google`). Roda semanalmente, publica um
  relatório no resumo da execução e **nunca reprova um PR** — mudança de
  domínio às vezes é rebranding e às vezes é só um CDN, e essa diferença exige
  julgamento humano.

---

## [2.0.0] — 2026-08-25

Reestruturação a partir de uma auditoria completa do repositório. O diagnóstico
em uma frase: **os 131 itens do README tinham o mesmo peso visual, então todos
pareciam obrigatórios.** O projeto respondia com autoridade *"que cursos
gratuitos existem?"*, mas não respondia *"o que eu faço na segunda de manhã?"*.

### Corrigido — veracidade

- **ISC² Certified in Cybersecurity (CC) removida como certificação gratuita.**
  O programa *One Million Certified in Cybersecurity* encerrou novas inscrições
  em **20/05/2026**. A CC estava listada como 100 % gratuita em três lugares,
  incluindo a recomendação nº 2 do ranking para iniciantes.
- **Cursos da Cybrary retirados do caminho crítico de todas as trilhas.**
  Desde **24/07/2025** a Cybrary libera apenas o primeiro curso de cada trilha.
  Eram 14 linhas (12 % do catálogo) e sustentavam o Nível 1 inteiro do roadmap
  de GRC. Continuam no catálogo, marcados `a validar`.
- **Security Blue Team → Centri.** O domínio antigo respondia HTTP 302 e o CI
  aceitava 302 como saudável. Links atualizados.
- **Google Cloud Skills Boost → Google Skills** (`skills.google`), mesma causa.
- **Badge `cursos 150+` corrigido.** A contagem incluía ferramentas
  (`semgrep.dev`, `trivy.dev`), plataformas e páginas de documentação.
- **Link do LFD121 corrigido** — apontava para a listagem geral da OpenSSF.
- **Links "abra uma issue" corrigidos** — apontavam para o arquivo markdown do
  template em vez do formulário de issue.
- **Numeração quebrada** no roadmap de Cloud Security (ia de `1.` para `3.`).
- **Legenda:** 🎧 e 🔓 estavam sendo usados na coluna *Certificado*, onde a
  própria legenda só admitia ✅ / ❌ / —.

### Adicionado — arquitetura

- **`START-HERE.md`** — triagem em três perguntas, matriz origem × destino, e a
  seção **"o que NÃO estudar agora"**, com o motivo de cada área não ser porta
  de entrada.
- **`FOUNDATIONS.md`** — a Base Comum: **8 itens**, três trilhos em paralelo,
  compartilhada por todas as trilhas.
- **`PREREQUISITES.md`** — matriz de pré-requisitos por área e **tabela de
  profundidade** (1 Conhecer → 5 Quebrar) respondendo *"até onde preciso
  estudar isso?"* para 17 tecnologias × 8 carreiras.
- **`CATALOG.md`** — o catálogo completo, agora **gerado** e rotulado por papel:
  📘 Curso · 🧪 Lab · 📖 Referência · 🏛️ Plataforma. Cerca de 23 % das linhas
  antigas não eram cursos e estavam em tabelas de curso.
- **`checkpoints/`** — CP1, CP2 e CP3 com competências **demonstráveis**, nunca
  "concluí o curso X".
- **`labs/`** — prática separada de curso, com a **regra 1:2** e o freio
  "pare de fazer curso aqui" de cada trilha.
- **`certifications/`** — o que é gratuito de verdade, o que tem treinamento
  grátis e exame pago, e o que deixou de ser gratuito.
- **`data/courses.yml`** — fonte única de verdade, com campo `validado` que
  registra quando a **gratuidade** foi confirmada na fonte oficial.
- **`scripts/build_catalog.py`** e **`scripts/check_consistency.py`**.
- **Workflow `consistency`** — reprova trilha que cite recurso fora do catálogo,
  que passe de 6 itens 🟥 Must, ou que dependa de recurso `a_validar`.
- **Issue template "curso virou pago"** — a contribuição que nenhuma automação
  substitui.

### Adicionado — conteúdo

- **Windows e Active Directory**, a maior lacuna do repositório: trilha AD DS do
  Microsoft Learn, Sysinternals, GOAD e Windows Fundamentals.
- **Prática de terminal**: OverTheWire Bandit.
- **Análise de tráfego**: documentação e capturas do Wireshark.
- **NIST CSF 2.0** e treinamento oficial do **MITRE ATT&CK** (5 módulos).
- **Threat Intelligence de verdade**: arcX CTI 101 (gratuito, com certificação
  FTIA) e Introduction to OSINT.
- **DFIR prático**: CyberDefenders e Blue Team Labs Online.
- **Detection engineering**: SigmaHQ e os cursos gratuitos nomeados da Splunk.
- **Containers**: Kubernetes Goat.
- **Criptografia prática**: Cryptopals.
- **Redes acessíveis**: Cloudflare Learning Center.
- **CTF de entrada**: picoCTF.
- **LetsDefend**: 6 cursos gratuitos com link direto, no lugar de 3 linhas
  apontando para a home.
- **Semgrep Academy**: 6 cursos gratuitos com certificado, antes invisíveis
  fora do roadmap de AppSec.
- **MDN HTTP** promovido ao catálogo — era pré-requisito de 4 trilhas e existia
  só dentro de um roadmap.

### Alterado

- **`README.md`** encolheu de **447 para ~124 linhas** e virou roteador: aviso
  "você não precisa fazer tudo", tabela "quem é você", os 8 itens do núcleo e os
  links para as trilhas. O conteúdo não foi apagado — foi realocado.
- **`roadmaps/` → `paths/`**, com template obrigatório de 10 seções, pesos
  🟥/🟧/🟨/⬜, projeto obrigatório e checkpoint. Os arquivos antigos viraram
  stubs para não quebrar links.
- **Três trilhas novas**: `threat-intel.md`, `dfir.md` e `malware-re.md`.
- **Estimativas de tempo recalibradas.** O repositório afirmava 13–17 meses até
  AppSec e 3–4 meses até SOC — uma diferença de 4× produzida por duas
  metodologias diferentes convivendo. Agora todas medem *tempo até estar pronto
  para se candidatar*.
- **ICS300** saiu do Nível 3 do roadmap de SOC para uma categoria própria de
  OT/ICS, marcada como não sendo porta de entrada.
- **Blocos "escolha UM"** onde havia redundância: 12 introduções à segurança,
  7 cursos de Python, 3 de Linux, 3 de redes.
- **`CONTRIBUTING.md`** separa contribuição de catálogo (barreira baixa) de
  curadoria de trilha (barreira alta) e documenta a regra dos pesos.
- **`link-check`** deixou de aceitar 302 e 403.

### Removido

- ISC² CC como certificação gratuita (3 ocorrências).
- Cybrary *OWASP Top 10 — 2021* (edição desatualizada; a 2025 está publicada).
- Cybrary *Network Basics* e *Intro to Python* (redundantes e com gratuidade incerta).
- Bradesco *Linguagem de Programação Python* e ENAP *Aprendendo com Python*
  (redundância pura — sete cursos ensinavam o mesmo Python básico).
- Doze linhas que apontavam para páginas genéricas em vez do recurso, entre elas
  três "cursos" diferentes da Palo Alto com a mesma URL de home.

---

## [1.0.0] — 2026-07-12

### Adicionado

- Estrutura inicial do repositório (README, governança, roadmaps, `.github`).
- Curadoria organizada por categoria e idioma.
- Roadmaps: AppSec, Blue Team/SOC, Red Team/Pentest, Cloud Security, DevSecOps,
  Bug Bounty, GRC, IAM, AI & LLM Security.
- Pasta `courses/` com modelo de ficha.
- Workflow de verificação automática de links e templates de issue/PR.

---

> Ao contribuir, adicione suas mudanças em **[Não lançado]** seguindo as
> categorias _Adicionado_, _Alterado_, _Corrigido_ e _Removido_.
