export default function Queue({ incidents, selected, onSelect, onResolve }) {
  return (
    <section className="panel">
      <h2>Waiting incidents ({incidents.length})</h2>
      {incidents.length === 0 && <p className="muted">No open incidents. Send a report to begin.</p>}
      <ul className="queue">
        {incidents.map((item) => (
          <li key={item.id} className={`${item.priority} ${item.id === selected ? "active" : ""}`}>
            <button className="incident" onClick={() => onSelect(item.id)}>
              <span className="top-line">
                <strong>{item.type}</strong>
                <em className="badge">{item.priority}</em>
              </span>
              <span>{item.location}</span>
              <span className="muted">{item.report}</span>
            </button>
            <div className="foot">
              <span className="muted">{item.created.slice(11, 16)}</span>
              <button className="link" onClick={() => onResolve(item.id)}>Mark resolved</button>
            </div>
          </li>
        ))}
      </ul>
    </section>
  );
}
