#!/usr/bin/env python3
"""Compone el correo con el draft de LinkedIn de un post, sin enlaces que Gmail redirija.

Gmail reescribe cada enlace que se pulsa como https://www.google.com/url?q=...; si se copia
de ahí, a LinkedIn llega la URL de Google. Para evitarlo, el cuerpo HTML trocea cada URL en
varios nodos de texto (los "." y el "://" van en su propio <span>), de modo que el autoenlazado
no reconoce ninguna URL y no hay clic que redirigir. Al seleccionar y copiar el texto, la URL
sale entera y limpia. El cuerpo en texto plano queda como alternativa para clientes sin HTML.

Uso:
    python3 .agents/skills/manage-blog/scripts/linkedin_email.py <slug>

Imprime un JSON con subject, body y htmlBody, listo para mcp__Gmail__send_message.
"""
from __future__ import annotations

import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
SITE = "https://demetriotahoces.github.io"
# URLs con esquema y dominios sueltos ("talepip.com"): Gmail autoenlaza los dos.
URL_RE = re.compile(r"(?:https?://)?(?:[a-z0-9-]+\.)+[a-z]{2,}(?:/[^\s<>\"]*)?", re.I)


def titulo_del_post(slug: str) -> str:
    post = (ROOT / "blog" / "posts" / f"{slug}.html").read_text(encoding="utf-8")
    m = re.search(r"<h1[^>]*>(.*?)</h1>", post, re.S)
    if not m:
        sys.exit(f"error: sin <h1> en blog/posts/{slug}.html")
    return html.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip()


def url_sin_autoenlace(url: str) -> str:
    """Trocea la URL en nodos de texto que ningún autoenlazador reconoce como URL."""
    partes = re.split(r"(://|\.)", url)
    return "".join(
        f"<span>{html.escape(p)}</span>" if p in ("://", ".") else html.escape(p)
        for p in partes
    )


def cuerpo_html(texto: str) -> str:
    trozos, ultimo = [], 0
    for m in URL_RE.finditer(texto):
        trozos.append(html.escape(texto[ultimo:m.start()]))
        trozos.append(url_sin_autoenlace(m.group(0)))
        ultimo = m.end()
    trozos.append(html.escape(texto[ultimo:]))
    return '<div style="white-space:pre-wrap">' + "".join(trozos) + "</div>"


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    slug = sys.argv[1]
    draft = ROOT / "blog" / "linkedin-drafts" / f"{slug}.txt"
    if not draft.exists():
        sys.exit(f"error: no existe {draft.relative_to(ROOT)}")
    texto = draft.read_text(encoding="utf-8").rstrip("\n")
    texto += f"\n\nImagen: {SITE}/blog/assets/{slug}.png"
    print(json.dumps(
        {
            "subject": f"Draft LinkedIn: {titulo_del_post(slug)}",
            "body": texto,
            "htmlBody": cuerpo_html(texto),
        },
        ensure_ascii=False,
        indent=2,
    ))


if __name__ == "__main__":
    main()
