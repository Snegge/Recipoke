"""Erzeugt lokale GitLab-Importdateien; keine Netzwerk- oder Git-Zugriffe."""
import csv
from pathlib import Path
import re
from urllib.parse import quote, unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parents[1]
PROJECT = "https://gitlab.ai.it.hs-worms.de/inf4155/Recipoke"
WIKI = {path.resolve(): path.stem for path in (ROOT / "wiki").glob("*.md")}
LINK = re.compile(r"(!?\[[^\]]*\])\(([^)]+)\)")


def render(text, source):
    def replace(match):
        label, destination = match.groups()
        if urlsplit(destination).scheme or destination.startswith("#"):
            return match.group(0)
        relative, _, anchor = unquote(destination).partition("#")
        target = (source.parent / relative).resolve()
        assert target.is_file(), f"Fehlendes Linkziel: {source}: {destination}"
        if target.name == "ausgangszustand.json":
            return label[1:-1] + " (lokaler historischer Hash-Nachweis)"
        if target in WIKI:
            url = f"{PROJECT}/-/wikis/{quote(WIKI[target])}"
        else:
            url = f"{PROJECT}/-/blob/main/{quote(target.relative_to(REPO).as_posix())}"
        return f"{label}({url}{'#' + anchor if anchor else ''})"

    return LINK.sub(replace, text)


def main():
    # Diese festen Pfade entsprechen der Übernahmeanleitung für dieses Projekt.
    output = ROOT / "import"
    (output / "wiki").mkdir(parents=True, exist_ok=True)
    source = ROOT / "issues/US-01.md"
    assert render("[Vision](../wiki/Vision.md#kern-use-cases)", source) == (
        f"[Vision]({PROJECT}/-/wikis/Vision#kern-use-cases)"
    )
    assert render("[US-02](US-02.md)", source) == (
        f"[US-02]({PROJECT}/-/blob/main/docs/gitlab-blueprint/issues/US-02.md)"
    )
    assert render("[Extern](https://example.org) [Hier](#hier)", source) == (
        "[Extern](https://example.org) [Hier](#hier)"
    )

    backlog = (ROOT / "BACKLOG.md").read_text(encoding="utf-8")
    identifiers = re.findall(r"^\| \[((?:US|EPIC)-\d{2}) –", backlog, re.M)
    expected = {f"US-{i:02}" for i in range(1, 9)} | {f"EPIC-{i:02}" for i in range(1, 7)}
    assert len(identifiers) == 14 and set(identifiers) == expected
    rows = []
    for identifier in identifiers:
        source = ROOT / "issues" / f"{identifier}.md"
        text = source.read_text(encoding="utf-8")
        title, body = text.split("\n", 1)
        assert title.startswith(f"# {identifier} – ")
        label_line = next(line for line in text.splitlines() if "Priorität / Labels" in line)
        labels = list(dict.fromkeys(re.findall(r"`([^`]+)`", label_line)))
        assert len(labels) == 5 and "verification:pending" in labels
        assert ("epic" in labels) == identifier.startswith("EPIC-")
        description = render(body.strip(), source)
        description += "\n\n/label " + " ".join(f'~"{label}"' for label in labels) + "\n"
        assert all(urlsplit(link).scheme == "https" for _, link in LINK.findall(description))
        assert "assets/wireframes/" not in description
        rows.append({"title": title[2:], "description": description})

    destination = output / "issues.csv"
    with destination.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=["title", "description"])
        writer.writeheader()
        writer.writerows(rows)
    with destination.open(encoding="utf-8", newline="") as stream:
        assert list(csv.DictReader(stream)) == rows

    assert len(WIKI) == 4
    for source in WIKI:
        text = render(source.read_text(encoding="utf-8"), source)
        assert "assets/wireframes/" not in text
        assert all(urlsplit(link).scheme == "https" for _, link in LINK.findall(text))
        (output / "wiki" / source.name).write_text(text, encoding="utf-8")
    print("OK: 14 CSV-Issues und 4 Wiki-Seiten lokal erzeugt; Links, Labels und CSV-Roundtrip geprüft.")


if __name__ == "__main__":
    main()
