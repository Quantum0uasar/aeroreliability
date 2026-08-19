export default async function Home() {
  // Fetch data directly from your Python FastAPI backend
  const compRes = await fetch('http://127.0.0.1:8000/api/v1/top-components/737', { cache: 'no-store' });
  const components = await compRes.json();

  const riskRes = await fetch('http://127.0.0.1:8000/api/v1/high-risk', { cache: 'no-store' });
  const risks = await riskRes.json();

  return (
    <main className="p-10 bg-slate-50 min-h-screen text-slate-900 font-sans">
      <div className="max-w-5xl mx-auto">
        <header className="mb-10 border-b pb-6">
          <h1 className="text-4xl font-extrabold tracking-tight text-slate-900 mb-2">AeroReliability Intelligence</h1>
          <p className="text-slate-500 text-lg">Predictive Maintenance & Risk Modeling System</p>
        </header>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
          
          {/* Top Components Panel */}
          <div className="bg-white p-6 rounded-xl shadow-sm border border-slate-200">
            <h2 className="text-xl font-bold mb-4 text-slate-800">Top 737 Wear Components (2020-2025)</h2>
            <ul className="space-y-3">
              {components.map((c, i) => (
                <li key={i} className="flex justify-between items-center border-b border-slate-100 pb-2 last:border-0">
                  <span className="font-semibold text-slate-700">{c.COMPONENT}</span>
                  <span className="text-slate-500 bg-slate-100 px-3 py-1 rounded-full text-sm">
                    {c.total_reports.toLocaleString()} reports
                  </span>
                </li>
              ))}
            </ul>
          </div>

          {/* Machine Learning Risk Panel */}
          <div className="bg-white p-6 rounded-xl shadow-sm border border-slate-200">
            <h2 className="text-xl font-bold mb-4 text-slate-800">Predicted High-Risk Anomalies (2025)</h2>
<p className="text-sm text-slate-500 mb-4">ML identified &gt; 20% YoY reporting increases</p>            <ul className="space-y-3">
              {risks.slice(0, 5).map((r, i) => (
                <li key={i} className="flex justify-between items-center border-b border-slate-100 pb-2 last:border-0">
                  <span className="font-semibold text-slate-700">{r.MODEL} : {r.COMPONENT}</span>
                  <span className="bg-red-50 text-red-700 border border-red-200 px-2 py-1 rounded text-xs font-bold tracking-wider">
                    HIGH PRIORITY
                  </span>
                </li>
              ))}
            </ul>
          </div>

        </div>
      </div>
    </main>
  );
}