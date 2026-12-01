import { useQuery } from "@tanstack/react-query";

import { api, ApiError } from "../api/client";
import type { Health, Language, ModelsStatus } from "../api/types";
import { describeModel, describeModelShort } from "../lib/modelBadge";
import type { Theme } from "../lib/useTheme";
import { BrandMark, Icon } from "./Icon";

type Props = {
  language: Language;
  theme: Theme;
  onLanguage: (language: Language) => void;
  onTheme: () => void;
};

function useHealth() {
  return useQuery({
    queryKey: ["health"],
    queryFn: async (): Promise<Health> => {
      try {
        return (await api.health()).data;
      } catch (error) {
        // 503 still carries the component breakdown in meta
        if (error instanceof ApiError) return { status: "not_ready", ...(error.meta as Omit<Health, "status">) };
        throw error;
      }
    },
    refetchInterval: 15_000,
  });
}

function SystemDetails({ status, health, language }: { status: ModelsStatus; health?: Health; language: Language }) {
  const vi = language === "vi";
  const rows: [string, string][] = [
    [vi ? "Hệ đang phục vụ" : "Served system", describeModel(status, language).text],
    ["served_run", status.served_run],
    ["model_version", health?.model_version ?? status.model_version],
    ["lbr_run", typeof status.lbr_run === "string" ? status.lbr_run : "—"],
    ["taxonomy", `${status.taxonomy_version} · ${String(status.taxonomy_sha256).slice(0, 12)}…`],
    [vi ? "Thiết bị" : "Device", status.device],
  ];
  return (
    <dl className="system-details">
      {rows.map(([term, value]) => (
        <div key={term}>
          <dt>{term}</dt>
          <dd className={term.includes("_") || term === "taxonomy" ? "mono" : ""}>{value}</dd>
        </div>
      ))}
    </dl>
  );
}

export function TopBar({ language, theme, onLanguage, onTheme }: Props) {
  const health = useHealth();
  const models = useQuery({ queryKey: ["models"], queryFn: async () => (await api.models()).data, refetchInterval: 15_000 });
  const vi = language === "vi";
  const ready = health.data?.status === "ready";
  const badge = models.data ? describeModelShort(models.data, language) : null;
  const other: Language = vi ? "en" : "vi";
  const statusText = health.data
    ? `${ready ? (vi ? "Sẵn sàng" : "Ready") : vi ? "Chưa sẵn sàng" : "Not ready"} · ${vi ? "CSDL" : "DB"} ${health.data.database ? "✓" : "✗"} · ${vi ? "Mô hình" : "Model"} ${health.data.inference ? "✓" : "✗"}`
    : vi ? "Đang kiểm tra…" : "Checking…";
  return (
    <header className="topbar">
      <div className="brand">
        <BrandMark />
        <div>
          <p className="brand-name">{vi ? "Sổ âm thanh môi trường" : "Environmental sound log"}</p>
          <p className="brand-sub">{vi ? "Phát hiện · mô tả có bằng chứng · truy vấn có trích dẫn" : "Detection · grounded captions · cited retrieval"}</p>
        </div>
      </div>
      <div className="topbar-tools">
        <span className={`health ${ready ? "is-ok" : "is-warn"}`} role="status" title={statusText}>
          <span className="health-dot" aria-hidden="true" />
          <span className="health-text">{statusText}</span>
        </span>
        {badge && models.data && (
          <details className="model-chip" data-demo={badge.demo}>
            <summary>
              <span className="model-name">{badge.name}</span>
              <span className="model-tag">{badge.tag}</span>
              <span className="visually-hidden">{vi ? " — chi tiết hệ thống" : " — system details"}</span>
              <Icon name="chevron" size={14} />
            </summary>
            <div className="popover" role="group" aria-label={vi ? "Chi tiết hệ thống" : "System details"}>
              <p className="popover-title">{vi ? "Chi tiết hệ thống" : "System details"}</p>
              <SystemDetails status={models.data} health={health.data} language={language} />
            </div>
          </details>
        )}
        <button type="button" className="ghost lang-switch" lang={other} onClick={() => onLanguage(other)}>
          {vi ? "English" : "Tiếng Việt"}
        </button>
        <button
          type="button"
          className="ghost icon-button"
          aria-label={theme === "dark" ? (vi ? "Chuyển sang giao diện sáng" : "Switch to light theme") : vi ? "Chuyển sang giao diện tối" : "Switch to dark theme"}
          onClick={onTheme}
        >
          <Icon name={theme === "dark" ? "sun" : "moon"} />
        </button>
      </div>
    </header>
  );
}
