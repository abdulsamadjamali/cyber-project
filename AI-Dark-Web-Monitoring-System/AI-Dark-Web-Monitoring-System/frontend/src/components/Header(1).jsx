import { Activity, ShieldCheck } from "lucide-react";

export default function Header({ status }) {
  const isOnline = status === "ok";

  return (
    <header className="flex flex-col gap-4 border-b border-white/10 bg-void/80 px-4 py-4 backdrop-blur md:flex-row md:items-center md:justify-between md:px-8">
      <div className="flex items-center gap-3">
        <div className="grid h-11 w-11 place-items-center rounded border border-cyber/40 bg-cyber/10 shadow-glow">
          <ShieldCheck className="h-6 w-6 text-cyber" />
        </div>
        <div>
          <p className="font-mono text-xs uppercase tracking-[0.22em] text-cyber">Threat Intelligence Platform</p>
          <h1 className="text-xl font-semibold text-slate-50 md:text-2xl">DarkTrace AI Monitor</h1>
        </div>
      </div>

      <div className="flex items-center gap-3 rounded border border-white/10 bg-panel px-4 py-3">
        <Activity className={isOnline ? "h-5 w-5 text-cyber" : "h-5 w-5 text-danger"} />
        <div>
          <p className="text-xs text-slate-400">API Status</p>
          <p className="font-mono text-sm uppercase text-slate-100">{isOnline ? "Operational" : "Degraded"}</p>
        </div>
      </div>
    </header>
  );
}
