const SCALE = 100;

const LETTERS = { "Fire station": "F", "Hospital": "H", "Police station": "P", "Rescue centre": "R" };

export default function CityMap({ map, incident, route, routeError, blocked, onToggleRoad, onOpenAll }) {
  if (!map) return <section className="panel"><p>Loading map…</p></section>;

  const points = {};
  map.places.forEach((place) => {
    points[place.name] = { x: place.x * SCALE, y: place.y * SCALE };
  });
  const stations = {};
  Object.keys(map.stations).forEach((service) => {
    map.stations[service].forEach((name) => {
      stations[name] = service;
    });
  });

  return (
    <section className="panel map-panel">
      <h2>City map</h2>
      <div className="summary" aria-live="polite">
        {!incident && <p>Select an incident to find the fastest rescue route.</p>}
        {incident && route && (
          <>
            <div className="eta">
              <strong>{route.minutes}</strong>
              <span>min</span>
            </div>
            <div>
              <p className="big">{route.station} to {incident.location}</p>
              <ol className="steps">
                {route.path.map((name) => <li key={name}>{name}</li>)}
              </ol>
              <p className="muted">A* checked {route.explored} places to find this route.</p>
            </div>
          </>
        )}
        {routeError && <p className="error">{routeError}</p>}
      </div>

      <div className="map-scroll">
        <svg viewBox="20 40 960 720" role="group" aria-label="Map of the sample city">
          {map.roads.map((road) => {
            const a = points[road.from];
            const b = points[road.to];
            const closed = blocked.includes(road.id);
            const line = { x1: a.x, y1: a.y, x2: b.x, y2: b.y };
            return (
              <g key={road.id} className="road" role="button" tabIndex="0" aria-pressed={closed}
                aria-label={`Road from ${road.from} to ${road.to}`}
                onClick={() => onToggleRoad(road.id)}
                onKeyDown={(e) => e.key === "Enter" && onToggleRoad(road.id)}>
                <line {...line} className="hit" />
                <line {...line} className={closed ? "closed" : `traffic${road.traffic}`} />
              </g>
            );
          })}
          {route && <polyline key={route.path.join()} className="route" pathLength="1" points={route.path.map((n) => `${points[n].x},${points[n].y}`).join(" ")} />}
          {map.places.map((place) => {
            const { x, y } = points[place.name];
            const isTarget = incident?.location === place.name;
            const service = stations[place.name];
            const kind = isTarget ? "target" : service ? "station" : "place";
            return (
              <g key={place.name} className={kind}>
                {isTarget && <circle className="ring" cx={x} cy={y} r="28" />}
                <circle cx={x} cy={y} r={kind === "place" ? 9 : 19} />
                {service && <text className="letter" x={x} y={y + 6}>{LETTERS[service]}</text>}
                <text x={x} y={y + 36}>{place.name}</text>
              </g>
            );
          })}
        </svg>
      </div>

      <ul className="legend">
        <li><i className="k-station" />Station: F fire, H hospital, P police, R rescue</li>
        <li><i className="k-target" />Incident</li>
        <li><i className="k-route" />Fastest route</li>
        <li><i className="k-busy" />Busy road</li>
        <li><i className="k-closed" />Closed road</li>
      </ul>
      <p className="muted">Click a road to close or reopen it. The route updates by itself.</p>
      {blocked.length > 0 && <button className="link" onClick={onOpenAll}>Reopen all roads ({blocked.length})</button>}
    </section>
  );
}
