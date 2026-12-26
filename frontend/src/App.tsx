const modules = [
  {
    name: "Farmer records",
    description: "Maintain farmer profiles and their associated farms.",
    status: "Foundation pending",
  },
  {
    name: "Farm records",
    description: "Capture farm details and district information.",
    status: "Foundation pending",
  },
  {
    name: "Crop records",
    description: "Record crops, seasons and planting dates.",
    status: "Foundation pending",
  },
  {
    name: "Observations",
    description: "Capture dated field observations against crops.",
    status: "Foundation pending",
  },
];

export default function App() {
  return (
    <main className="page-shell">
      <header className="topbar">
        <a className="brand" href="/" aria-label="OfflineLink Zambia home">
          <span className="brand-mark">OL</span>
          <span>OfflineLink <strong>Zambia</strong></span>
        </a>
        <span className="environment-label">Development foundation</span>
      </header>

      <section className="intro">
        <p className="eyebrow">OFFLINE-FIRST AGRICULTURAL DATA COLLECTION</p>
        <h1>Keep fieldwork moving, even when connectivity does not.</h1>
        <p className="intro-copy">
          A research application foundation for locally captured agricultural
          records and reliable synchronization under unstable network conditions.
        </p>
        <div className="status-line">
          <span className="status-dot" />
          Interface scaffold loaded
        </div>
      </section>

      <section className="section-heading">
        <div>
          <p className="eyebrow">APPLICATION MODULES</p>
          <h2>Data collection workspace</h2>
        </div>
        <span className="module-count">04 modules planned</span>
      </section>

      <section className="module-grid" aria-label="Planned application modules">
        {modules.map((module, index) => (
          <article className="module-card" key={module.name}>
            <span className="module-index">0{index + 1}</span>
            <h3>{module.name}</h3>
            <p>{module.description}</p>
            <span className="module-status">{module.status}</span>
          </article>
        ))}
      </section>

      <footer className="footer">
        <span>OfflineLink Zambia</span>
        <span>Research prototype · Not connected to a backend yet</span>
      </footer>
    </main>
  );
}
