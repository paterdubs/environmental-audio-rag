import type { CSSProperties } from "react";

import type { Filters, Language, Temporal } from "../api/types";
import {
  addClass, MAX_CLASSES, MAX_MIN_S, MAX_TOLERANCE_S, PREDICATES, removeClass, removeDuration, removeTemporal,
  setDuration, setTemporal, swapTemporal, usesTolerance,
} from "../lib/filterEdit";
import type { TaxonomyView } from "../lib/useTaxonomy";
import { Icon } from "./Icon";

export type FilterSource = "parsed" | "edited" | "manual";

type Props = {
  filters: Filters;
  source: FilterSource;
  language: Language;
  taxonomy: TaxonomyView;
  onChange: (next: Filters) => void;
};

function ClassSelect({ value, label, taxonomy, language, onChange }: {
  value: string; label: string; taxonomy: TaxonomyView; language: Language; onChange: (id: string) => void;
}) {
  return (
    <span className="class-select" style={{ "--dot": taxonomy.color(value) } as CSSProperties}>
      <select value={value} aria-label={label} onChange={(e) => onChange(e.target.value)}>
        {taxonomy.classes.map((c) => <option key={c.class_id} value={c.class_id}>{taxonomy.name(c.class_id, language)}</option>)}
      </select>
    </span>
  );
}

function RemoveButton({ label, onClick }: { label: string; onClick: () => void }) {
  return (
    <button type="button" className="ghost icon-button small" aria-label={label} title={label} onClick={onClick}>
      <Icon name="close" size={14} />
    </button>
  );
}

const SOURCE_TEXT: Record<FilterSource, { vi: string; en: string }> = {
  parsed: { vi: "từ câu hỏi", en: "from your question" },
  edited: { vi: "đã sửa tay", en: "edited by you" },
  manual: { vi: "tự đặt", en: "set by hand" },
};

export function FilterBuilder({ filters, source, language, taxonomy, onChange }: Props) {
  const vi = language === "vi";
  const name = (id: string) => taxonomy.name(id, language);
  const classes = filters.classes_all ?? [];
  const pair: [string, string] = classes.length >= 2 ? [classes[0], classes[1]] : [taxonomy.order[0], taxonomy.order[1] ?? taxonomy.order[0]];
  const temporal = filters.temporal;
  const duration = filters.duration;
  const empty = classes.length === 0 && !temporal && !duration;
  return (
    <div className="builder" data-capture="filters" aria-label={vi ? "Bộ lọc sẽ dùng để tìm" : "Filter used for the search"} role="group">
      <div className="builder-head">
        <p className="builder-title">{source === "parsed" ? (vi ? "Hệ thống hiểu câu hỏi là" : "Your question was read as") : vi ? "Bộ lọc" : "Filter"}</p>
        <span className={`source-tag is-${source}`}>{SOURCE_TEXT[source][language]}</span>
      </div>
      {classes.length > 0 && (
        <div className="builder-row">
          <span className="row-label">{vi ? "Có đủ các lớp" : "Contains all of"}</span>
          <div className="chips">
            {classes.map((id) => (
              <span className="chip" key={id}>
                <span className="dot" style={{ background: taxonomy.color(id) }} aria-hidden="true" />
                {name(id)}
                <RemoveButton label={`${vi ? "Bỏ lớp" : "Remove class"} ${name(id)}`} onClick={() => onChange(removeClass(filters, id))} />
              </span>
            ))}
          </div>
        </div>
      )}
      {temporal && (
        <div className="builder-row is-sentence">
          <span className="row-label">{vi ? "Thứ tự thời gian" : "Time order"}</span>
          <div className="sentence">
            <ClassSelect value={temporal.a} label={vi ? "Lớp thứ nhất của quan hệ thời gian" : "First class of the time relation"} taxonomy={taxonomy} language={language}
              onChange={(a) => onChange(setTemporal(filters, { a }, pair))} />
            <select className="predicate" value={temporal.predicate} aria-label={vi ? "Quan hệ thời gian" : "Time relation"}
              onChange={(e) => onChange(setTemporal(filters, { predicate: e.target.value as Temporal["predicate"] }, pair))}>
              {PREDICATES.map((p) => <option key={p.id} value={p.id}>{p[language]}</option>)}
            </select>
            <ClassSelect value={temporal.b} label={vi ? "Lớp thứ hai của quan hệ thời gian" : "Second class of the time relation"} taxonomy={taxonomy} language={language}
              onChange={(b) => onChange(setTemporal(filters, { b }, pair))} />
            <button type="button" className="ghost icon-button small" onClick={() => onChange(swapTemporal(filters))}
              aria-label={vi ? "Đổi chỗ hai lớp" : "Swap the two classes"} title={vi ? "Đổi chỗ hai lớp" : "Swap the two classes"}>
              <Icon name="swap" size={15} />
            </button>
            {usesTolerance(temporal.predicate) && (
              <label className="inline-number">
                {vi ? "cho phép chồng tối đa" : "allow overlap up to"}
                <input type="number" min={0} max={MAX_TOLERANCE_S} step={0.5} value={temporal.tolerance_s}
                  onChange={(e) => onChange(setTemporal(filters, { tolerance_s: Number(e.target.value) }, pair))} />
                s
              </label>
            )}
            <RemoveButton label={vi ? "Bỏ điều kiện thứ tự thời gian" : "Remove the time-order condition"} onClick={() => onChange(removeTemporal(filters))} />
          </div>
        </div>
      )}
      {duration && (
        <div className="builder-row is-sentence">
          <span className="row-label">{vi ? "Độ dài" : "Duration"}</span>
          <div className="sentence">
            <ClassSelect value={duration.class_id} label={vi ? "Lớp cần kéo dài" : "Class that must last"} taxonomy={taxonomy} language={language}
              onChange={(id) => onChange(setDuration(filters, id, duration.min_s))} />
            <label className="inline-number">
              {vi ? "kéo dài hơn" : "longer than"}
              <input type="number" min={0.1} max={MAX_MIN_S} step={1} value={duration.min_s}
                onChange={(e) => onChange(setDuration(filters, duration.class_id, Number(e.target.value)))} />
              s
            </label>
            <RemoveButton label={vi ? "Bỏ điều kiện độ dài" : "Remove the duration condition"} onClick={() => onChange(removeDuration(filters))} />
          </div>
        </div>
      )}
      {empty && <p className="builder-empty">{vi ? "Chưa có điều kiện nào. Thêm ít nhất một điều kiện để tìm." : "No condition yet. Add at least one to search."}</p>}
      <div className="builder-add">
        {classes.length < MAX_CLASSES && (
          <select className="add-select" value="" aria-label={vi ? "Thêm lớp phải có" : "Add a required class"}
            onChange={(e) => e.target.value && onChange(addClass(filters, e.target.value))}>
            <option value="">{vi ? "+ Lớp phải có" : "+ Required class"}</option>
            {taxonomy.classes.filter((c) => !classes.includes(c.class_id)).map((c) => (
              <option key={c.class_id} value={c.class_id}>{name(c.class_id)}</option>
            ))}
          </select>
        )}
        {!temporal && (
          <button type="button" className="ghost add-button" onClick={() => onChange(setTemporal(filters, {}, pair))}>
            <Icon name="plus" size={14} />{vi ? "Thứ tự thời gian" : "Time order"}
          </button>
        )}
        {!duration && (
          <button type="button" className="ghost add-button" onClick={() => onChange(setDuration(filters, pair[0], 10))}>
            <Icon name="plus" size={14} />{vi ? "Độ dài tối thiểu" : "Minimum duration"}
          </button>
        )}
      </div>
    </div>
  );
}
