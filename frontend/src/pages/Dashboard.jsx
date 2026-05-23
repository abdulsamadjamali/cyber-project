import { useEffect, useState } from "react";

import { getAlerts, getHealth, scanThreat } from "../api/client.js";
import AlertsPanel from "../components/AlertsPanel.jsx";
import Analytics from "../components/Analytics.jsx";
import Header from "../components/Header.jsx";
import RiskCard from "../components/RiskCard.jsx";
import SearchPanel from "../components/SearchPanel.jsx";

export default function Dashboard() {
  const [query, setQuery] = useState("admin@example.com password leak database dump");
  const [result, setResult] = useState(null);
  const [alerts, setAlerts] = useState([]);
  const [status, setStatus] = useState("unknown");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  async function refreshAlerts() {
    const data = await getAlerts();
    setAlerts(data.alerts || []);
  }

  useEffect(() => {
    async function bootstrap() {
      try {
        const health = await getHealth();
        setStatus(health.status);
        await refreshAlerts();
      } catch (apiError) {
        setStatus("offline");
        setError(apiError.message);
      }
    }

    bootstrap();
  }, []);

  async function handleSubmit(event) {
    event.preventDefault();
    setError("");
    setLoading(true);

    try {
      const data = await scanThreat(query);
      setResult(data);
      await refreshAlerts();
    } catch (apiError) {
      setError(apiError.message);
    } finally {
      setLoading(false);
    }
  }

  return (
    <main className="min-h-screen bg-void text-slate-100">
      <Header status={status} />
      <SearchPanel query={query} setQuery={setQuery} onSubmit={handleSubmit} loading={loading} />

      <section className="mx-auto grid max-w-6xl gap-5 px-4 py-6 md:px-8 xl:grid-cols-[1.2fr_0.8fr]">
        <div className="space-y-5">
          {error && (
            <div className="rounded border border-danger/40 bg-danger/10 p-4 text-sm text-danger">
              Backend connection issue: {error}
            </div>
          )}
          <RiskCard result={result} />
          <Analytics result={result} />
        </div>
        <AlertsPanel alerts={alerts} />
      </section>
    </main>
  );
}
