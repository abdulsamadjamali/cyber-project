import { Loader2, Radar, Search } from "lucide-react";

export default function SearchPanel({ query, setQuery, onSubmit, loading }) {
  return (
    <section className="border-b border-white/10 bg-panelSoft px-4 py-5 md:px-8">
      <form onSubmit={onSubmit} className="mx-auto flex max-w-6xl flex-col gap-3 md:flex-row">
        <label className="sr-only" htmlFor="scan-query">
          Search indicator
        </label>
        <div className="relative flex-1">
          <Search className="pointer-events-none absolute left-4 top-1/2 h-5 w-5 -translate-y-1/2 text-slate-500" />
          <input
            id="scan-query"
            value={query}
            onChange={(event) => setQuery(event.target.value)}
            className="h-14 w-full rounded border border-white/10 bg-void px-12 py-4 font-mono text-sm text-slate-100 outline-none ring-0 transition placeholder:text-slate-600 focus:border-cyber/70"
            placeholder="email, domain, username, paste text, or leak phrase"
          />
        </div>
        <button
          type="submit"
          disabled={loading}
          className="inline-flex h-14 items-center justify-center gap-2 rounded border border-cyber/40 bg-cyber px-5 py-4 font-semibold text-slate-950 transition hover:bg-cyber/90 disabled:cursor-not-allowed disabled:opacity-70"
        >
          {loading ? <Loader2 className="h-5 w-5 animate-spin" /> : <Radar className="h-5 w-5" />}
          Scan
        </button>
      </form>
    </section>
  );
}
