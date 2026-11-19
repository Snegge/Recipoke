"""Rein lesender Dokumentationscheck; keine App, keine Git-/Netzwerk-Schreibzugriffe."""
from pathlib import Path
from urllib.parse import unquote
import csv
import hashlib
import json
import re

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parents[1]


def slug(text):
    text = re.sub(r"[`*]", "", text).lower()
    return re.sub(r"[^\w\- ]", "", text).replace(" ", "-")


def links(text):
    return re.findall(r"!?\[[^\]]*\]\(([^)]+)\)", text)


# Kleine Selbstprüfung der für diese Unterlagen benötigten Link-/Ankerformen.
assert slug("Q-01 – Produkt, Vorlagen und Architektur") == "q-01--produkt-vorlagen-und-architektur"
assert links("![Bild](a.svg) [Quelle](a%20b.md#ziel)") == ["a.svg", "a%20b.md#ziel"]

markdown = sorted(ROOT.rglob("*.md"))
link_count = 0
for path in markdown:
    text = path.read_text(encoding="utf-8")
    assert "\ufffd" not in text, f"Encodingfehler: {path}"
    for destination in links(text):
        if re.match(r"[a-z]+://", destination):
            continue
        target, _, fragment = unquote(destination).partition("#")
        resolved = (path.parent / target).resolve() if target else path
        assert resolved.exists(), f"Defekter Link: {path.name} -> {destination}"
        if fragment and resolved.suffix == ".md":
            headings = re.findall(r"^#+ (.+)$", resolved.read_text(encoding="utf-8"), re.M)
            assert fragment in {slug(h) for h in headings}, f"Defekter Anker: {destination}"
        link_count += 1

vision = (ROOT / "wiki/Vision.md").read_text(encoding="utf-8").split("\n\n")[1]
sentences = re.findall(r"[^.!?]+[.!?]", vision)
assert 3 <= len(sentences) <= 5
assert all(word in vision for word in ["Recipoke", "Menschen", "verstreuten", "finden"])

stories = sorted((ROOT / "issues").glob("US-*.md"))
epics = sorted((ROOT / "issues").glob("EPIC-*.md"))
assert [p.stem for p in stories] == [f"US-{i:02}" for i in range(1, 9)]
assert [p.stem for p in epics] == [f"EPIC-{i:02}" for i in range(1, 7)]
for path in stories:
    text = path.read_text(encoding="utf-8")
    for required in ["**Story:", "**Nutzen:", "Use-Case", "Priorität", "Entwicklungsstand", "Prüfstatus", "Required", "Abhängigkeiten", "## Umfang und Abgrenzung", "## Akzeptanzkriterien", "## Anmerkungen: Details und Testfälle", "## Developer Tasks", "## Definition of Done", "## Open Issues"]:
        assert required in text, f"{path.name}: {required} fehlt"
    assert len(re.findall(r"^- AK\d+:", text, re.M)) >= 4
    assert "Eingaben / Ausgangslage | Aktion | Erwartetes Ergebnis" in text
for path in epics:
    text = path.read_text(encoding="utf-8")
    assert "`epic`" in text and "Grober Umfang" in text and "Abgrenzung" in text
    assert "## Akzeptanzkriterien" not in text

with (ROOT / "import/issues.csv").open(encoding="utf-8", newline="") as stream:
    imported = list(csv.DictReader(stream))
assert len(imported) == 14
assert {row["title"].split(" ")[0] for row in imported} == {p.stem for p in stories + epics}
for row in imported:
    assert row["description"].count("\n/label ") == 1
    assert "assets/wireframes/" not in row["description"]
    assert all(destination.startswith("https://") for destination in links(row["description"]))

utility = (ROOT / "wiki/Utility-Tree.md").read_text(encoding="utf-8")
scenarios = re.split(r"^## QS-\d+ .+$", utility, flags=re.M)[1:]
assert 3 <= len(scenarios) <= 5 and "Modifiability" in utility
for scenario in scenarios:
    for field in ["Quelle des Stimulus", "Stimulus", "Umgebung", "Betroffenes Artefakt", "Reaktion", "Messbares Reaktionsmaß", "**Ziel:", "Bedeutung", "Risiko"]:
        assert field in scenario, f"Szenariofeld fehlt: {field}"
assert "```mermaid" in utility

wireframes = (ROOT / "wiki/Wireframes.md").read_text(encoding="utf-8")
screen_ids = re.findall(r"^## (WF-\d{2}) – ", wireframes, re.M)
assert screen_ids == [f"WF-{i:02}" for i in range(1, 6)]

api = (ROOT / "wiki/API-Entwurf.md").read_text(encoding="utf-8")
rows = [line.split("|")[1:-1] for line in api.splitlines() if re.match(r"\| API-\d+ \|", line)]
assert len(rows) == 15
contract = json.loads((REPO / "contracts/recipoke.openapi.json").read_text(encoding="utf-8"))
api_ids = set()
for row in rows:
    assert len(row) == 9, row
    ident, route, method = [cell.strip().strip("`") for cell in row[:3]]
    assert ident not in api_ids
    api_ids.add(ident)
    assert method.lower() in contract["paths"].get(route, {}), f"API fehlt im Vertrag: {method} {route}"
    assert row[-1].strip() == "vorhanden"

known = {p.stem for p in stories + epics} | set(screen_ids) | api_ids
known |= {f"UC-{i:02}" for i in range(1, 5)} | {f"QS-{i:02}" for i in range(1, 6)} | {f"UX-{i:02}" for i in range(1, 4)}
for path in markdown:
    refs = set(re.findall(r"\b(?:US|EPIC|WF|API|UC|QS|UX)-\d{2}\b", path.read_text(encoding="utf-8")))
    assert refs <= known, f"Unbekannte IDs: {path}: {refs-known}"

adr = (ROOT / "decisions/ADR-001-Technologie-Stack.md").read_text(encoding="utf-8")
assert all("## " + section in adr for section in ["Status und Einordnung", "Kontext", "Entscheidung", "Betrachtete Alternativen", "Konsequenzen"])

baseline = json.loads((ROOT / "nachweise/ausgangszustand.json").read_text(encoding="utf-8-sig"))
hash_count = 0
for repo in baseline:
    for relative, expected in repo["files"].items():
        path = Path(repo["repository"]) / relative
        assert path.is_file(), f"Ausgangsdatei fehlt: {path}"
        actual = hashlib.sha256(path.read_bytes()).hexdigest().upper()
        assert actual == expected, f"Ausgangsdatei verändert: {path}"
        hash_count += 1

print(f"OK: {len(markdown)} Markdown-Dateien, {link_count} lokale Links/Anker, {len(sentences)} Visionssätze.")
print(f"OK: {len(stories)} Core-Stories, {len(epics)} Epics, {len(scenarios)} Szenarien, {len(screen_ids)} Screen-Zuordnungen, {len(rows)} API-Operationen.")
print(f"OK: {hash_count} Ausgangsdateien außerhalb Blueprint unverändert (SHA256).")
print("Grenzen: Struktur-/Dateiprüfung, kein Funktionsnachweis; Git-Status/HEAD separat lesend vergleichen.")
