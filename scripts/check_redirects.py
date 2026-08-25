#!/usr/bin/env python3
"""Procura recursos cujo host de destino mudou — sinal de rebranding.

O link check aceita 302/307 de propósito: redirecionar por idioma ou região é
normal. O que NÃO é normal é o host final ser diferente do host de origem.
Foi assim que `securityblue.team -> centri.org` e
`cloudskillsboost.google -> skills.google` passaram meses despercebidos.

Este script é INFORMATIVO e sempre sai com código 0. Uma mudança de domínio
precisa de julgamento humano: às vezes é rebranding, às vezes é só um CDN.

Uso:  python3 scripts/check_redirects.py
"""
from __future__ import annotations

import pathlib
import sys
import urllib.error
import urllib.request
from urllib.parse import urlparse

try:
    import yaml
except ImportError:  # pragma: no cover
    print("Faltou PyYAML — pulando a verificação.")
    sys.exit(0)

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "courses.yml"
UA = "Mozilla/5.0 (compatible; TrilhaInfoSec-RedirectWatch/1.0)"
TIMEOUT = 20


def raiz(host: str) -> str:
    """Domínio registrável aproximado: os dois últimos rótulos.

    Suficiente para o que interessa aqui — `www.foo.com` e `app.foo.com` são o
    mesmo dono; `foo.com` e `bar.org` não são.
    """
    partes = (host or "").lower().split(".")
    return ".".join(partes[-2:]) if len(partes) >= 2 else host


def destino_final(url: str) -> tuple[str | None, str | None]:
    """Devolve (url_final, erro)."""
    req = urllib.request.Request(url, headers={"User-Agent": UA}, method="GET")
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
            return resp.geturl(), None
    except urllib.error.HTTPError as e:
        # 403/429 são comuns para runner de CI e não dizem nada sobre o domínio
        return (e.url if getattr(e, "url", None) else None), f"HTTP {e.code}"
    except Exception as e:  # rede, DNS, TLS, timeout
        return None, type(e).__name__


def main() -> int:
    data = yaml.safe_load(DATA.read_text(encoding="utf-8"))

    mudou, inacessivel = [], []
    for item in data:
        url = item["url"]
        origem = raiz(urlparse(url).hostname or "")
        final, erro = destino_final(url)
        if final:
            chegada = raiz(urlparse(final).hostname or "")
            if chegada and chegada != origem:
                mudou.append((item, final, chegada))
        elif erro:
            inacessivel.append((item, erro))

    print("## 🔀 Vigia de redirecionamento\n")
    print(f"{len(data)} recursos verificados.\n")

    if mudou:
        print(f"### ⚠️ {len(mudou)} recurso(s) mudaram de domínio\n")
        print("Confirme se é rebranding (atualize a URL em `data/courses.yml`) "
              "ou só um CDN (ignore).\n")
        print("| Recurso | De | Para |")
        print("|---|---|---|")
        for item, final, chegada in mudou:
            origem = raiz(urlparse(item["url"]).hostname or "")
            print(f"| [{item['nome']}]({item['url']}) | `{origem}` | `{chegada}` |")
        print()
    else:
        print("### ✅ Nenhuma mudança de domínio detectada\n")

    if inacessivel:
        print(f"<details><summary>{len(inacessivel)} não verificáveis "
              "(403, rate limit, timeout — normal para runner de CI)</summary>\n")
        for item, erro in inacessivel:
            print(f"- {item['nome']} — {erro}")
        print("\n</details>")

    # Sempre 0: mudança de domínio pede julgamento humano, não reprova build.
    return 0


if __name__ == "__main__":
    sys.exit(main())
