const LEVELS = ["Critical", "High", "Medium", "Low"];

export default function Stats({ incidents }) {
  return (
    <ul className="stats">
      {LEVELS.map((level) => (
        <li key={level} className={level}>
          <strong>{incidents.filter((item) => item.priority === level).length}</strong>
          <span>{level}</span>
        </li>
      ))}
    </ul>
  );
}
