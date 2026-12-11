"""Vetrina del sito: progetti preferiti e progetti oscurati, letti da data/vetrina.json.

Perché esiste. Il proprietario sceglie dalla pagina quali progetti mettere in evidenza con la
stella e quali togliere dal sito (richiesta del 2026-12-10, voce 43 della roadmap di my-cv). Il sito
è statico su GitHub Pages e non può scrivere nel repository: la scelta si fa in locale con la
modalità di modifica e diventa pubblica con un commit manuale del file dati.

Che cosa fa, nella build pubblica:
- un progetto oscurato non viene generato in nessuna lingua: i suoi file entrano in exclude_docs,
  quindi spariscono da menu, ricerca e sitemap; le righe di tabella e le voci di elenco che lo
  collegano vengono tolte, e ogni altro collegamento diventa testo semplice, così la build
  --strict non trova collegamenti rotti e nessuna pagina pubblicata lo nomina con un link;
- un preferito porta una stella davanti al collegamento nelle righe di tabella e negli elenchi, e
  compare nella sezione «In evidenza» della pagina d'ingresso, nell'ordine del file.

Con VETRINA_MODIFICA=1 (solo `mkdocs serve` in locale) niente viene tolto: i progetti oscurati
restano visibili e attenuati, e ogni pagina riceve i dati della vetrina per lo script
docs/javascripts/vetrina.js, che aggiunge i comandi stella e occhio e scarica il file aggiornato.
La build pubblica non contiene mai l'elenco degli oscurati.
"""
from __future__ import annotations

import json
import os
import re
from pathlib import Path

SEZIONI = ("personal", "company", "academic", "courses")
LINGUE = ("", ".en", ".es")
ETICHETTA_EVIDENZA = {"it": "In evidenza", "en": "Featured", "es": "Destacados"}
STELLA = "★"

_stato: dict = {"preferiti": [], "oscurati": [], "modifica": False, "radice": None}


def _carica(radice: Path) -> dict:
    percorso = radice / "data" / "vetrina.json"
    if not percorso.is_file():
        return {"preferiti": [], "oscurati": []}
    dati = json.loads(percorso.read_text(encoding="utf-8"))
    for chiave in ("preferiti", "oscurati"):
        for ident in dati.get(chiave, []):
            sezione, _, slug = ident.partition("/")
            if sezione not in SEZIONI or not slug:
                raise ValueError(f"vetrina.json: identificativo non valido in {chiave}: {ident!r}")
    return dati


def on_config(config, **kwargs):
    radice = Path(config["config_file_path"]).parent
    dati = _carica(radice)
    _stato.update(
        preferiti=list(dati.get("preferiti", [])),
        oscurati=list(dati.get("oscurati", [])),
        modifica=os.environ.get("VETRINA_MODIFICA") == "1",
        radice=radice,
    )
    if _stato["oscurati"] and not _stato["modifica"]:
        from pathspec.gitignore import GitIgnoreSpec

        righe = []
        if config.get("exclude_docs") is not None:
            righe = [str(p.pattern) if hasattr(p, "pattern") else str(p) for p in config["exclude_docs"].patterns]
        for ident in _stato["oscurati"]:
            sezione, _, slug = ident.partition("/")
            righe.extend(f"/{sezione}/{slug}{lingua}.md" for lingua in LINGUE)
        config["exclude_docs"] = GitIgnoreSpec.from_lines(righe)
    return config


def _lingua(src_uri: str) -> str:
    m = re.search(r"\.(en|es)\.md$", src_uri)
    return m.group(1) if m else "it"


def _regex_link(ident: str) -> re.Pattern:
    sezione, _, slug = ident.partition("/")
    bersaglio = rf"(?:\.\./)?(?:{sezione}/)?{re.escape(slug)}\.md(?:#[^)]*)?"
    return re.compile(rf"\[([^\]]+)\]\({bersaglio}\)")


def _titolo(ident: str, lingua: str) -> str:
    sezione, _, slug = ident.partition("/")
    suffisso = "" if lingua == "it" else f".{lingua}"
    for candidato in (f"{slug}{suffisso}.md", f"{slug}.md"):
        percorso = _stato["radice"] / "docs" / sezione / candidato
        if percorso.is_file():
            for riga in percorso.read_text(encoding="utf-8").splitlines():
                if riga.startswith("# "):
                    return riga[2:].strip()
    return slug


def _evidenza(lingua: str, pagina_src: str) -> str:
    if not _stato["preferiti"]:
        return ""
    base = "" if "/" not in pagina_src else "../"
    righe = [f"## {ETICHETTA_EVIDENZA[lingua]}", ""]
    for ident in _stato["preferiti"]:
        if ident in _stato["oscurati"] and not _stato["modifica"]:
            continue
        sezione, _, slug = ident.partition("/")
        righe.append(f"- {STELLA} [{_titolo(ident, lingua)}]({base}{sezione}/{slug}.md)")
    righe.append("")
    return "\n".join(righe)


def on_page_markdown(markdown, page, config, files, **kwargs):
    src = page.file.src_uri
    righe = markdown.split("\n")
    if not _stato["modifica"]:
        for ident in _stato["oscurati"]:
            rx = _regex_link(ident)
            righe = [r for r in righe if not (rx.search(r) and re.match(r"\s*(\||[-*+] |\d+\. )", r))]
            righe = [rx.sub(r"\1", r) for r in righe]
    for ident in _stato["preferiti"]:
        rx = _regex_link(ident)
        righe = [
            rx.sub(lambda m: f"{STELLA} {m.group(0)}", r) if re.match(r"\s*(\||[-*+] |\d+\. )", r) and STELLA not in r else r
            for r in righe
        ]
    testo = "\n".join(righe)
    if re.fullmatch(r"index(\.(en|es))?\.md", src):
        blocco = _evidenza(_lingua(src), src)
        if blocco:
            parti = testo.split("\n## ", 1)
            testo = parti[0].rstrip() + "\n\n" + blocco + ("\n## " + parti[1] if len(parti) > 1 else "")
    return testo


def on_post_page(output, page, config, **kwargs):
    if not _stato["modifica"]:
        return output
    dati = json.dumps({"preferiti": _stato["preferiti"], "oscurati": _stato["oscurati"]}, ensure_ascii=False)
    script = f"<script>window.VETRINA = {{modifica: true, dati: {dati}}};</script>"
    return output.replace("</body>", script + "</body>", 1)
