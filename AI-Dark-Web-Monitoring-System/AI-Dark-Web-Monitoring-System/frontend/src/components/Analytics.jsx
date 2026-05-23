const bars = [
  { label: "Credential", value: 82, color: "bg-danger" },
  { label: "Email", value: 64, color: "bg-cyber" },
  { label: "Dump", value: 48, color: "bg-amber" },
  { label: "Username", value: 36, color: "bg-sky-400" },
];

export default function Analytics({ result }) {
  const indicators = result?.indicators || [];

  return (
    <section className="rounded border border-white/10 bg-panel p-5">
      <p className="font-mono text-xs uppercase tracking-[0.2em] text-slate-500">Analytics</p>
      <h2 className="mt-1 text-lg font-semibold text-slate-50">Signal Breakdown</h2>

      <div className="mt-5 space-y-4">
        {bars.map((bar) => (
          <div key={bar.label}>
            <div className="mb-2 flex justify-between text-sm">
              <span className="text-slate-300">{bar.label}</span>
              <span className="font-mono text-slate-500">{bar.value}%</span>
            </div>
            <div className="h-2 rounded bg-void">
              <div className={`h-2 rounded ${bar.color}`} style={{ width: `${bar.value}%` }} />
            </div>
          </div>
        ))}
      </div>

      <div className="mt-6 border-t border-white/10 pt-5">
        <h3 className="text-sm font-semibold text-slate-100">Detected Indicators</h3>
        <div className="mt-3 space-y-2">
          {indicators.length === 0 ? (
            <p className="text-sm text-slate-500">No indicators detected yet.</p>
          ) : (
            indicators.map((indicator) => (
              <div key={`${indicator.label}-${indicator.weight}`} className="rounded border border-white/10 bg-void p-3">
                <div className="flex items-center justify-between gap-3">
                  <p className="text-sm font-semibold text-slate-100">{indicator.label}</p>
                  <span className="font-mono text-xs text-cyber">+{indicator.weight}</span>
                </div>
                <p className="mt-1 text-xs text-slate-500">{indicator.description}</p>
              </div>
            ))
          )}
        </div>
      </div>
    </section>
  );
}
