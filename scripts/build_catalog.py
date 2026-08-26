#!/usr/bin/env python3
"""Gera CATALOG.md a partir de data/courses.yml.

O catálogo é dado; CATALOG.md é apresentação. Nunca edite CATALOG.md à mão —
edite data/courses.yml e rode:

    python3 scripts/build_catalog.py

Uso:
    python3 scripts/build_catalog.py            # escreve CATALOG.md
    python3 scripts/build_catalog.py --check    # falha se CATALOG.md estiver desatualizado
"""
from __future__ import annotations

import datetime as dt
import pathlib
import re
import sys

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.exit("Faltou PyYAML.  pip install pyyaml")

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "courses.yml"
OUT = ROOT / "CATALOG.md"

PAPEL = {
    "curso": ("📘", "Curso"),
    "lab": ("🧪", "Lab"),
    "referencia": ("📖", "Referência"),
    "plataforma": ("🏛️", "Plataforma"),
}
IDIOMA = {"pt": "🇧🇷", "en": "🇺🇸", "es": "🇪🇸"}
NIVEL = {"iniciante": "🟢", "intermediario": "🟡", "avancado": "🔴"}
CERT = {"sim": "✅", "nao": "❌", "varia": "—"}
TIPO = {"gratuito": "💯", "audit": "🎧", "freemium": "🔓"}

# ordem e títulos das seções do catálogo
SECOES = [
    ("fundamentos", "🧱 Fundamentos de TI"),
    ("redes", "🌐 Redes"),
    ("linux", "🐧 Linux"),
    ("windows", "🪟 Windows e Active Directory"),
    ("programacao", "🐍 Programação"),
    ("web", "🕸️ Desenvolvimento web e banco de dados"),
    ("git", "🔀 Git e versionamento"),
    ("seguranca-intro", "🛡️ Introdução à Segurança"),
    ("blue-team", "🔵 Blue Team / SOC"),
    ("siem", "📊 SIEM, SOAR e Detection Engineering"),
    ("dfir", "🚨 Incident Response e DFIR"),
    ("threat-intel", "🧠 Threat Intelligence e MITRE ATT&CK"),
    ("osint", "🕵️ OSINT"),
    ("purple-team", "🟣 Purple Team"),
    ("pentest", "🔴 Pentest e Red Team"),
    ("bug-bounty", "🎯 Bug Bounty"),
    ("mobile", "📱 Segurança Mobile"),
    ("re-malware", "🧬 Reverse Engineering e Malware"),
    ("appsec", "🧩 Application Security"),
    ("api-security", "🔌 API Security"),
    ("devsecops", "⚙️ DevSecOps"),
    ("cloud", "☁️ Cloud Security"),
    ("containers", "☸️ Containers e Kubernetes"),
    ("iam", "🔑 IAM e Identidade"),
    ("cripto", "🔐 Criptografia"),
    ("grc", "📋 GRC, risco e frameworks"),
    ("ai-security", "🤖 AI e LLM Security"),
    ("ot-ics", "🏭 OT / ICS"),
    ("labs", "🧪 Labs, CTFs e plataformas de prática"),
    ("ferramentas", "🛠️ Ferramentas"),
    ("certificacoes", "🎓 Certificações"),
]

HEADER = """<!-- ⚠️  ARQUIVO GERADO — não edite à mão.
     Fonte: data/courses.yml   ·   Gerador: scripts/build_catalog.py
     Para alterar qualquer linha aqui, edite o YAML e rode:
         python3 scripts/build_catalog.py
-->

# 📚 Catálogo completo

Todos os recursos gratuitos catalogados pelo projeto, agrupados por assunto.

> ### Isto é um catálogo, não uma lista de tarefas
>
> **Você não precisa fazer nada desta página.** Ela existe para consulta — para
> quando você já sabe o que procura.
>
> Se você quer saber **o que estudar e em que ordem**, não comece aqui:
> comece em **[START-HERE.md](START-HERE.md)**. A maioria das pessoas que
> consegue a primeira vaga usa entre 8 e 15 destes {total} recursos.

## Legenda

| Campo | Valores |
|---|---|
| **Papel** | 📘 Curso (você conclui) · 🧪 Lab (você faz) · 📖 Referência (você consulta, nunca termina) · 🏛️ Plataforma (catálogo de terceiros) |
| **Idioma** | 🇧🇷 Português · 🇺🇸 Inglês · 🇪🇸 Espanhol |
| **Nível** | 🟢 Iniciante · 🟡 Intermediário · 🔴 Avançado |
| **Cert.** | ✅ Sim · ❌ Não · — Varia |
| **Tipo** | 💯 100% gratuito · 🎧 Audit (grátis sem certificado) · 🔓 Freemium (parte grátis) |
| **Validado** | data em que alguém confirmou **na fonte oficial** que continua gratuito |

> ⚠️ Linhas marcadas **`a validar`** têm gratuidade em dúvida e **não podem ser
> citadas como obrigatórias em nenhuma trilha**. Confirmou que um deles está
> pago? [Abra uma issue](https://github.com/ggeorgeazevedo/Trilha-de-Cursos-Gratuitos-para-InfoSec/issues/new?template=curso-virou-pago.yml).

"""


def cell_idioma(item):
    return " ".join(IDIOMA.get(i, i) for i in item.get("idioma", []))


def linha(item):
    emoji, _ = PAPEL[item["papel"]]
    nome = item["nome"].replace("|", "\\|")
    nome_cel = f'[{nome}]({item["url"]})'
    if item.get("status") == "a_validar":
        nome_cel += " **`a validar`**"
    horas = f'~{item["horas"]}h' if item.get("horas") else "—"
    nivel = NIVEL.get(item.get("nivel", ""), "—")
    cells = [
        emoji,
        nome_cel,
        item["fornecedor"].replace("|", "\\|"),
        cell_idioma(item),
        nivel,
        CERT.get(item["cert"], "—"),
        TIPO.get(item["tipo"], "—"),
        horas,
        str(item["validado"]),
    ]
    if item.get("aviso"):
        aviso = item["aviso"].replace("|", "\\|")
        cells[1] += f"<br><sub>{aviso}</sub>"
    return "| " + " | ".join(cells) + " |"


def anchor(titulo):
    """Reproduz o slug de âncora do GitHub para um título de seção.

    Regra: minúsculas, remove tudo que não seja \\w, espaço ou hífen, e troca
    CADA espaço por um hífen — sem colapsar espaços consecutivos. É por isso que
    "🔵 Blue Team / SOC" vira "-blue-team--soc" e não "-blue-team-soc".
    """
    s = titulo.lower()
    s = re.sub(r"[^\w \-]", "", s, flags=re.UNICODE)  # remove emoji e pontuação
    return s.replace(" ", "-")


def render(data):
    total = len(data)
    partes = [HEADER.format(total=total)]

    por_cat = {}
    for it in data:
        por_cat.setdefault(it["categoria"], []).append(it)

    conhecidas = {c for c, _ in SECOES}
    orfas = sorted(set(por_cat) - conhecidas)
    if orfas:
        sys.exit(f"Categorias sem seção definida em SECOES: {orfas}")

    # índice
    partes.append("## Índice\n")
    for cat, titulo in SECOES:
        itens = por_cat.get(cat)
        if not itens:
            continue
        partes.append(f"- [{titulo}](#{anchor(titulo)}) — {len(itens)}")
    partes.append("")

    ordem_papel = {"curso": 0, "lab": 1, "referencia": 2, "plataforma": 3}
    ordem_nivel = {"iniciante": 0, "intermediario": 1, "avancado": 2, "": 3}

    for cat, titulo in SECOES:
        itens = por_cat.get(cat)
        if not itens:
            continue
        itens.sort(
            key=lambda i: (
                ordem_papel[i["papel"]],
                ordem_nivel.get(i.get("nivel", ""), 3),
                i["nome"].lower(),
            )
        )
        partes.append(f"\n## {titulo}\n")
        partes.append("| | Recurso | Fornecedor | Idioma | Nível | Cert. | Tipo | Carga | Validado |")
        partes.append("|:--:|---|---|:--:|:--:|:--:|:--:|:--:|:--:|")
        for it in itens:
            partes.append(linha(it))

    stats = {}
    for it in data:
        stats[it["papel"]] = stats.get(it["papel"], 0) + 1
    partes.append(
        "\n---\n\n"
        f"<sub>{total} recursos catalogados — "
        f"{stats.get('curso', 0)} cursos, {stats.get('lab', 0)} labs, "
        f"{stats.get('referencia', 0)} referências, {stats.get('plataforma', 0)} plataformas. "
        "Gerado a partir de <code>data/courses.yml</code>. "
        "Contagem automática: se o número mudar, é porque o catálogo mudou.</sub>\n"
    )
    return "\n".join(partes)


def main():
    data = yaml.safe_load(DATA.read_text(encoding="utf-8"))
    novo = render(data)
    if "--check" in sys.argv:
        atual = OUT.read_text(encoding="utf-8") if OUT.exists() else ""
        if atual.strip() != novo.strip():
            sys.exit(
                "CATALOG.md está desatualizado em relação a data/courses.yml.\n"
                "Rode: python3 scripts/build_catalog.py"
            )
        print("CATALOG.md está em dia.")
        return
    OUT.write_text(novo, encoding="utf-8")
    print(f"CATALOG.md gerado: {len(data)} recursos, {dt.date.today()}")


if __name__ == "__main__":
    main()
