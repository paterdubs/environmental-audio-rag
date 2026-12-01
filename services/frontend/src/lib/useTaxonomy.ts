import { useQuery } from "@tanstack/react-query";
import { useMemo } from "react";

import { api } from "../api/client";
import type { ClassFamily, Language, Taxonomy, TaxonomyClass } from "../api/types";
import { familyColor } from "./palette";

export interface TaxonomyView {
  classes: TaxonomyClass[];
  families: ClassFamily[];
  order: string[];
  name: (classId: string, language: Language) => string;
  /** Family id of a class (ADR-0051); "other" for an id the API did not list. */
  family: (classId: string) => string;
  familyName: (familyId: string, language: Language) => string;
  /** Family colour, one lightness step per class inside the family. */
  color: (classId: string) => string;
  familyColor: (familyId: string) => string;
}

/** Pure builder, so the mapping is testable without React. */
export function buildTaxonomyView(data: Taxonomy): TaxonomyView {
  const classes = data.classes;
  const families = data.families ?? [];
  const familyIndex = new Map(families.map((f, index) => [f.family_id, index]));
  const byId = new Map(classes.map((c) => [c.class_id, c]));
  const shadeIndex = new Map<string, number>();
  const seen = new Map<string, number>();
  for (const c of classes) {
    const k = seen.get(c.family) ?? 0;
    shadeIndex.set(c.class_id, k);
    seen.set(c.family, k + 1);
  }
  const indexOf = (familyId: string) => familyIndex.get(familyId) ?? families.length;
  return {
    classes,
    families,
    order: classes.map((c) => c.class_id),
    name: (id, language) => {
      const entry = byId.get(id);
      return entry ? (language === "vi" ? entry.label_vi : entry.label_en) : id;
    },
    family: (id) => byId.get(id)?.family ?? "other",
    familyName: (id, language) => {
      const entry = families.find((f) => f.family_id === id);
      return entry ? (language === "vi" ? entry.label_vi : entry.label_en) : id;
    },
    color: (id) => familyColor(indexOf(byId.get(id)?.family ?? ""), shadeIndex.get(id) ?? 0),
    familyColor: (id) => familyColor(indexOf(id), 0),
  };
}

/** Class list, names, families and colours come from the API — the frontend declares no taxonomy. */
export function useTaxonomy(): TaxonomyView | undefined {
  const query = useQuery({ queryKey: ["taxonomy"], queryFn: api.taxonomy, staleTime: Infinity });
  return useMemo(() => (query.data ? buildTaxonomyView(query.data) : undefined), [query.data]);
}
