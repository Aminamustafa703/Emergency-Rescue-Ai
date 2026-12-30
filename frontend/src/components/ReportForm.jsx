import { useState } from "react";

const EXAMPLES = [
  { label: "Fire", report: "a house is on fire and people are trapped", location: "Old Bazaar" },
  { label: "Medical", report: "severe chest pain and sweating", location: "Lake View" },
  { label: "Accident", report: "two cars collided and road is blocked", location: "Main Market" },
  { label: "Flood", report: "flood water entering houses", location: "River Side" },
];

export default function ReportForm({ map, onSend }) {
  const [report, setReport] = useState("");
  const [location, setLocation] = useState("");
  const [type, setType] = useState("");
  const [error, setError] = useState("");
  const [notice, setNotice] = useState("");
  const [sending, setSending] = useState(false);

  async function submit(event) {
    event.preventDefault();
    setError("");
    setNotice("");
    setSending(true);
    try {
      const data = await onSend({ report, location, type });
      setNotice(`${data.incident.type}, ${data.incident.priority} priority. ${data.reason}.`);
      setReport("");
      setLocation("");
      setType("");
    } catch (problem) {
      setError(problem.message);
    }
    setSending(false);
  }

  function fill(example) {
    setReport(example.report);
    setLocation(example.location);
    setType("");
    setError("");
    setNotice("");
  }

  return (
    <form className="panel" onSubmit={submit}>
      <h2>New report</h2>
      <div className="examples">
        <span>Try an example</span>
        {EXAMPLES.map((example) => (
          <button key={example.label} type="button" onClick={() => fill(example)}>{example.label}</button>
        ))}
      </div>
      <label htmlFor="report">What is happening?</label>
      <textarea id="report" rows="3" maxLength="300" value={report}
        placeholder="Example: a house is on fire and people are trapped"
        onChange={(e) => setReport(e.target.value)} />

      <label htmlFor="location">Where?</label>
      <select id="location" value={location} onChange={(e) => setLocation(e.target.value)}>
        <option value="">Choose a location</option>
        {map?.places.map((place) => <option key={place.name}>{place.name}</option>)}
      </select>

      <label htmlFor="type">Type</label>
      <select id="type" value={type} onChange={(e) => setType(e.target.value)}>
        <option value="">Detect automatically</option>
        {map?.types.map((name) => <option key={name}>{name}</option>)}
      </select>

      {error && <p className="error" role="alert">{error}</p>}
      <button className="primary" disabled={sending}>{sending ? "Sending…" : "Send report"}</button>
      {notice && <p className="notice" role="status">{notice}</p>}
    </form>
  );
}
