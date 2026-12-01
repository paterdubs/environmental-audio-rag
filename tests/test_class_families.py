"""Display families (ADR-0051): every SED class in exactly one family, taxonomy untouched."""

from pathlib import Path

import pytest

from ml.class_families import load_class_families
from ml.taxonomy import load_taxonomy

ROOT = Path(__file__).parents[1]
TAXONOMY = load_taxonomy(ROOT / "ml/configs/taxonomy.yaml")
FAMILIES = ROOT / "ml/configs/class_families.yaml"
FORBIDDEN = ("cảnh báo", "nguy hiểm", "warning", "danger")


def test_every_sed_class_belongs_to_exactly_one_family() -> None:
    families = load_class_families(FAMILIES, TAXONOMY)
    listed = [c for family in families.families for c in family.classes]
    assert sorted(listed) == sorted(TAXONOMY.polyphonic_class_ids)
    assert len(listed) == len(set(listed)) == 21
    assert families.family_of("birds") == "animals"


def test_family_labels_are_bilingual_and_carry_no_danger_wording() -> None:
    for family in load_class_families(FAMILIES, TAXONOMY).families:
        assert family.label_vi and family.label_en
        text = f"{family.label_vi} {family.label_en}".lower()
        assert not any(word in text for word in FORBIDDEN)


def test_a_missing_or_duplicated_class_is_rejected(tmp_path) -> None:
    text = FAMILIES.read_text(encoding="utf-8")
    missing = tmp_path / "missing.yaml"
    missing.write_text(text.replace("      - glass_breaking\n", ""), encoding="utf-8")
    with pytest.raises(ValueError, match="missing=\\['glass_breaking'\\]"):
        load_class_families(missing, TAXONOMY)
    duplicated = tmp_path / "duplicated.yaml"
    duplicated.write_text(text.replace("      - music\n", "      - music\n      - birds\n"),
                          encoding="utf-8")
    with pytest.raises(ValueError, match="more than one family"):
        load_class_families(duplicated, TAXONOMY)
