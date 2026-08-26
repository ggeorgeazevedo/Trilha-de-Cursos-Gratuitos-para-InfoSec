#!/usr/bin/env python3
"""Verifica a consistência interna do repositório.

Foi escrito para pegar automaticamente as três classes de erro que a auditoria
de agosto/2026 encontrou à mão:

  1. trilha cita um curso que não existe no catálogo
     (27 cursos do antigo roadmaps/appsec.md eram invisíveis no README)
  2. trilha marca como obrigatório um recurso cuja gratuidade está em dúvida
     (o Nível 1 do antigo roadmaps/grc.md eram dois cursos Cybrary)
  3. trilha com Must demais — o limite de 6 é o mecanismo antiparalisia
  4. link relativo que não existe como arquivo
     (`../../issues/new?template=...` funciona na interface do GitHub mas NÃO
      é um caminho de arquivo — o link check reprova, e essa checagem pega
      antes de chegar lá)

Uso:  python3 scripts/check_consistency.py
"""
from __future__ import annotations

import pathlib
import re
import sys

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.exit("Faltou PyYAML.  pip install pyyaml")

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "courses.yml"

# arquivos de navegação: tudo que eles linkam para fora tem que estar no catálogo
NAV_GLOBS = ["paths/*.md", "checkpoints/*.md", "labs/*.md", "certifications/*.md"]
NAV_FILES = ["README.md", "START-HERE.md", "FOUNDATIONS.md", "PREREQUISITES.md"]

MAX_MUST = 6

# URLs externas que legitimamente NÃO são itens do catálogo
ALLOW_PREFIX = (
    "https://github.com/ggeorgeazevedo/",
    "https://img.shields.io/",
    "https://keepachangelog.com/",
    "https://creativecommons.org/",
    "https://www.contributor-covenant.org/",
    # fontes citadas como evidência de mudança de política, não como curso
    "https://www.isc2.org/",
    "https://help.cybrary.it/",
    "https://owasp.org/Top10/2025/",
)

LINK_RE = re.compile(r"\[[^\]]*\]\((https?://[^)\s]+)\)")
# LINK_RE só casa URL externa; esta casa QUALQUER alvo de link, inclusive relativo
LINK_ANY_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")

SECOES_OBRIGATORIAS = [
    "## ⚠️ Antes de começar",
    "## ✅ Pré-requisitos",
    "## 🎯 Conhecimentos CORE",
    "## 📚 Cursos",
    "## 🧪 Laboratórios",
    "## 🛠️ Projeto obrigatório",
    "## 🔬 Deep dive",
    "## 📈 Próximo nível profissional",
    "## ✅ Checkpoint",
]


def norm(url: str) -> str:
    return url.rstrip("/").split("#")[0]


def main() -> int:
    data = yaml.safe_load(DATA.read_text(encoding="utf-8"))
    catalogo = {norm(i["url"]): i for i in data}
    erros: list[str] = []
    avisos: list[str] = []

    arquivos = [ROOT / f for f in NAV_FILES if (ROOT / f).exists()]
    for g in NAV_GLOBS:
        arquivos += sorted(ROOT.glob(g))

    for f in arquivos:
        rel = f.relative_to(ROOT)
        texto = f.read_text(encoding="utf-8")

        # --- 1. todo link externo tem que estar no catálogo -------------------
        for url in LINK_RE.findall(texto):
            if url.startswith(ALLOW_PREFIX):
                continue
            if norm(url) not in catalogo:
                erros.append(
                    f"{rel}: link fora do catálogo -> {url}\n"
                    f"    adicione o recurso em data/courses.yml "
                    f"(ou a URL a ALLOW_PREFIX, se não for um recurso de estudo)"
                )

        # --- 1b. todo link relativo tem que existir como arquivo ou pasta ----
        for alvo in LINK_ANY_RE.findall(texto):
            if re.match(r"^(https?|mailto):", alvo) or alvo.startswith("#"):
                continue
            caminho = alvo.split("#")[0]
            if not caminho:
                continue
            if not (f.parent / caminho).exists():
                erros.append(
                    f"{rel}: link relativo não existe -> {alvo}\n"
                    f"    links como '../../issues/new?template=...' funcionam na\n"
                    f"    interface do GitHub, mas NÃO são caminhos de arquivo.\n"
                    f"    Use a URL absoluta do repositório."
                )

        if f.name == "_template.md" or rel.parts[0] != "paths":
            continue

        # --- 2. seções obrigatórias da trilha ---------------------------------
        for sec in SECOES_OBRIGATORIAS:
            if sec not in texto:
                erros.append(f"{rel}: falta a seção obrigatória '{sec}'")

        # --- 3. no máximo 6 Must ---------------------------------------------
        linhas_must = [
            ln for ln in texto.splitlines() if ln.lstrip().startswith("| 🟥")
        ]
        if len(linhas_must) > MAX_MUST:
            erros.append(
                f"{rel}: {len(linhas_must)} itens 🟥 Must — o limite é {MAX_MUST}.\n"
                f"    Se você não consegue caber em {MAX_MUST}, a trilha não está definida."
            )
        if not linhas_must:
            avisos.append(f"{rel}: nenhum item 🟥 Must encontrado")

        # --- 4. nada 'a validar' pode ser Must --------------------------------
        for ln in linhas_must:
            for url in LINK_RE.findall(ln):
                item = catalogo.get(norm(url))
                if item and item.get("status") == "a_validar":
                    erros.append(
                        f"{rel}: '{item['nome']}' está marcado como 🟥 Must, "
                        f"mas sua gratuidade está 'a validar'.\n"
                        f"    Nenhuma trilha pode depender de acesso incerto."
                    )

    for a in avisos:
        print(f"aviso: {a}")

    if erros:
        print(f"\n✗ {len(erros)} problema(s) de consistência:\n")
        for e in erros:
            print(f"  • {e}")
        return 1

    print(
        f"✓ consistência ok — {len(arquivos)} arquivos de navegação, "
        f"{len(catalogo)} recursos no catálogo."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
