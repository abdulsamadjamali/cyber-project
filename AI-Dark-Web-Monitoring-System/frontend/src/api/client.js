const API_URL = import.meta.env.VITE_API_URL || "http://localhost:8000";

async function request(path, options = {}) {
  const response = await fetch(`${API_URL}${path}`, {
    headers: {
      "Content-Type": "application/json",
      ...options.headers,
    },
    ...options,
  });

  if (!response.ok) {
    const message = await response.text();
    throw new Error(message || `Request failed with status ${response.status}`);
  }

  return response.json();
}

export function scanThreat(query) {
  return request("/scan", {
    method: "POST",
    body: JSON.stringify({ query }),
  });
}

export function getAlerts() {
  return request("/alerts");
}

export function getHealth() {
  return request("/health");
}

export { API_URL };
