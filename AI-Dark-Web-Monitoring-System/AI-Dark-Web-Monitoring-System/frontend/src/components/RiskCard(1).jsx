import { AlertTriangle, CheckCircle2, ShieldAlert } from "lucide-react";

const riskStyles = {
  HIGH: {
    className: "border-danger/50 bg-danger/10 text-danger",
    icon: ShieldAlert,
  },
  MEDIUM: {
    className: "border-amber/50 bg-amber/10 text-amber",
    icon: AlertTriangle,
  },
  LOW: {
    className: "border-cyber/50 bg-cyber/10 text-cyber",
    icon: CheckCircle2,
  },
};

export default function RiskCard({ result }) {
  const risk = result?.risk_level || "LOW";
  const style = riskStyles[risk] || riskStyles.LOW;
  const Icon = style.icon;

  return (
    <section className="rounded border border-white/10 bg-panel p-5 shadow-glow">
      <div className="flex items-start justify-between gap-4">
        <div>
          <p className="font-mono text-xs uppercase tracking-[0.2em] text-slate-500">Risk Classification</p>
          <div className="mt-3 flex items-center gap-3">
            <span className={`inline-flex items-center gap-2 rounded border px-3 py-2 font-mono text-sm ${style.className}`}>
              <Icon className="h-4 w-4" />
              {risk}
            </span>
            <span className="font-mono text-3xl font-semibold text-slate-50">{result?.risk_score ?? 0}</span>
          </div>
        </div>
        <div className="h-20 w-20 rounded-full border border-white/10 bg-void p-2">
          <div
            className="h-full rounded-full"
            style={{
              background: `conic-gradient(#19f6c7 ${(result?.risk_score ?? 0) * 3.6}deg, #1f2937 0deg)`,
            }}
          />
        </div>
      </div>

      <p className="mt-5 text-sm leading-6 text-slate-300">
        {result?.reason || "Run a scan to classify exposure risk using local AI rules."}
      </p>

      <div className="mt-5 grid gap-3 sm:grid-cols-3">
        {["emails", "domains", "usernames"].map((key) => (
          <div key={key} className="rounded border border-white/10 bg-void p-3">
            <p className="text-xs uppercase text-slate-500">{key}</p>
            <p className="mt-1 font-mono text-lg text-slate-100">{result?.matches?.[key]?.length ?? 0}</p>
          </div>
        ))}
      </div>
    </section>
  );
}
