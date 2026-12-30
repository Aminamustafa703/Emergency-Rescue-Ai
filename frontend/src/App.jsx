import { useEffect, useState } from "react";
import { api } from "./api.js";
import ReportForm from "./components/ReportForm.jsx";
import Stats from "./components/Stats.jsx";
import Queue from "./components/Queue.jsx";
import CityMap from "./components/CityMap.jsx";

function post(url, body) {
  return api(url, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
}

export default function App() {
  const [map, setMap] = useState(null);
  const [incidents, setIncidents] = useState([]);
  const [selected, setSelected] = useState(null);
  const [blocked, setBlocked] = useState([]);
  const [route, setRoute] = useState(null);
  const [routeError, setRouteError] = useState("");
  const [serverError, setServerError] = useState("");

  useEffect(() => {
    Promise.all([api("/api/map"), api("/api/incidents")])
      .then(([mapData, list]) => {
        setMap(mapData);
        setIncidents(list);
      })
      .catch(() => setServerError("Cannot reach the server. Start the backend, then refresh."));
  }, []);

  useEffect(() => {
    setRoute(null);
    setRouteError("");
    if (selected === null) return;
    let current = true;
    post("/api/route", { id: selected, blocked: blocked })
      .then((data) => current && setRoute(data))
      .catch((error) => current && setRouteError(error.message));
    return () => { current = false; };
  }, [selected, blocked]);

  async function sendReport(form) {
    const data = await post("/api/incidents", form);
    setIncidents(await api("/api/incidents"));
    setSelected(data.incident.id);
    return data;
  }

  async function resolve(id) {
    try {
      setIncidents(await api("/api/incidents/" + id, { method: "DELETE" }));
      if (id === selected) setSelected(null);
    } catch {
      setServerError("The incident could not be resolved. Check the backend.");
    }
  }

  function toggleRoad(id) {
    if (blocked.includes(id)) {
      setBlocked(blocked.filter((road) => road !== id));
    } else {
      setBlocked([...blocked, id]);
    }
  }

  const incident = incidents.find((item) => item.id === selected);

  return (
    <>
      <header>
        <h1>AI Emergency Rescue System</h1>
        <p>In a real emergency, call Rescue 1122.</p>
      </header>
      {serverError && <p className="banner" role="alert">{serverError}</p>}
      <Stats incidents={incidents} />
      <main>
        <div className="side">
          <ReportForm map={map} onSend={sendReport} />
          <Queue incidents={incidents} selected={selected} onSelect={setSelected} onResolve={resolve} />
        </div>
        <CityMap
          map={map}
          incident={incident}
          route={route}
          routeError={routeError}
          blocked={blocked}
          onToggleRoad={toggleRoad}
          onOpenAll={() => setBlocked([])}
        />
      </main>
    </>
  );
}
