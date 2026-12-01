"""Class families for display only (ADR-0051).

The 21 polyphonic SED classes are grouped into a few families so the UI can colour the
timeline by family (21 distinct colours cannot be told apart) and group its lanes. The
grouping lives outside ``taxonomy.yaml`` on purpose: editing it must not change
``taxonomy_sha256``, which the served model and the artifact freeze check against.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import yaml

from ml.taxonomy import Taxonomy


@dataclass(frozen=True)
class ClassFamily:
    family_id: str
    label_vi: str
    label_en: str
    classes: tuple[str, ...]


@dataclass(frozen=True)
class ClassFamilies:
    version: str
    families: tuple[ClassFamily, ...]

    def family_of(self, class_id: str) -> str:
        for family in self.families:
            if class_id in family.classes:
                return family.family_id
        raise KeyError(class_id)


def load_class_families(path: Path, taxonomy: Taxonomy) -> ClassFamilies:
    """Read the family file and fail fast unless every SED class sits in exactly one family."""
    raw = yaml.safe_load(path.read_text(encoding="utf-8"))
    families = tuple(
        ClassFamily(
            family_id=item["id"],
            label_vi=item["label_vi"],
            label_en=item["label_en"],
            classes=tuple(item["classes"]),
        )
        for item in raw["families"]
    )
    _validate(families, taxonomy)
    return ClassFamilies(version=str(raw["version"]), families=families)


def _validate(families: tuple[ClassFamily, ...], taxonomy: Taxonomy) -> None:
    ids = [family.family_id for family in families]
    if len(set(ids)) != len(ids):
        raise ValueError(f"Duplicate family id in {ids}")
    listed = [class_id for family in families for class_id in family.classes]
    duplicates = sorted({c for c in listed if listed.count(c) > 1})
    if duplicates:
        raise ValueError(f"Classes in more than one family: {duplicates}")
    expected = set(taxonomy.polyphonic_class_ids)
    unknown = sorted(set(listed) - expected)
    missing = sorted(expected - set(listed))
    if unknown or missing:
        raise ValueError(f"Family file does not match the SED classes: "
                         f"unknown={unknown} missing={missing}")
