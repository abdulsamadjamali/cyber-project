const severityClass = {
  HIGH: "text-danger border-danger/40 bg-danger/10",
  MEDIUM: "text-amber border-amber/40 bg-amber/10",
  LOW: "text-cyber border-cyber/40 bg-cyber/10",
};

export default function AlertsPanel({ alerts }) {
  return (
    <section className="rounded border border-white/10 bg-panel p-5">
      <div className="flex items-center justify-between gap-3">
        <div>
          <p className="font-mono text-xs uppercase tracking-[0.2em] text-slate-500">Live Alerts</p>
          <h2 className="mt-1 text-lg font-semibold text-slate-50">Exposure Queue</h2>
        </div>
        <span className="rounded border border-white/10 bg-void px-3 py-1 font-mono text-sm text-slate-300">
          {alerts.length}
        </span>
      </div>

      <div className="mt-4 space-y-3">
        {alerts.map((alert) => (
          <article key={alert.id} className="rounded border border-white/10 bg-void p-4">
            <div className="flex items-start justify-between gap-3">
              <div>
                <p className="font-mono text-xs text-slate-500">{alert.id}</p>
                <h3 className="mt-1 text-sm font-semibold text-slate-100">{alert.title}</h3>
              </div>
              <span className={`rounded border px-2 py-1 font-mono text-[11px] ${severityClass[alert.severity]}`}>
                {alert.severity}
              </span>
            </div>
            <div className="mt-3 flex flex-col gap-1 text-xs text-slate-500 sm:flex-row sm:items-center sm:justify-between">
              <span>{alert.source}</span>
              <time>{new Date(alert.created_at).toLocaleString()}</time>
            </div>
          </article>
        ))}
      </div>
    </section>
  );
}
