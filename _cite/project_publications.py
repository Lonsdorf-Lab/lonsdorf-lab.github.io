import re
from pathlib import Path

import yaml

from util import cite_with_manubot, log


def resolve_project_publications(citations, warnings):
    """Resolve the DOIs listed in project front matter using the citation pipeline."""
    catalog = {(citation.get("id") or "").lower(): citation for citation in citations}
    publications = {}
    seen = set()

    for path in sorted(Path("_projects").rglob("*.md")):
        parts = re.split(
            r"^---[ \t]*$", path.read_text(encoding="utf-8-sig"),
            maxsplit=2, flags=re.MULTILINE,
        )
        if len(parts) != 3 or parts[0].strip():
            continue

        try:
            front_matter = yaml.safe_load(parts[1]) or {}
        except yaml.YAMLError as error:
            warnings.append(f"{path}: could not read project front matter: {error}")
            continue
        if not isinstance(front_matter, dict):
            continue

        dois = front_matter.get("publications")
        if dois is None:
            continue
        if not isinstance(dois, list):
            warnings.append(f"{path}: publications must be a list of DOIs")
            continue

        for value in dois:
            doi = value.strip().lower() if isinstance(value, str) else ""
            if not re.fullmatch(r"10\.\d+/\S+", doi):
                warnings.append(f"{path}: invalid publication DOI {value!r}")
                continue
            if doi in seen:
                continue
            seen.add(doi)

            citation_id = f"doi:{doi}"
            citation = catalog.get(citation_id)
            if not citation or not citation.get("title"):
                try:
                    log(f"Resolving project publication {doi}")
                    citation = cite_with_manubot(citation_id)
                    if not citation.get("title"):
                        raise ValueError("metadata has no title")
                except Exception as error:
                    warnings.append(f"{path}: could not resolve {doi}: {error}")
                    continue
            publications[doi] = {
                "title": citation["title"],
                "authors": citation.get("authors"),
                "publisher": citation.get("publisher"),
                "date": citation.get("date"),
                "link": citation.get("link") or f"https://doi.org/{doi}",
            }

    return publications
