export default function HomePage() {
  return (
    <main className="min-h-screen bg-slate-950 text-white p-8">
      <div className="mx-auto max-w-4xl">
        <h1 className="text-5xl font-semibold mb-4">AIJOBAPPLIER</h1>
        <p className="text-lg leading-8 text-slate-300">
          AI-powered job application orchestration for modern candidates.
        </p>
        <div className="mt-10 grid gap-4 sm:grid-cols-2">
          <div className="rounded-3xl border border-slate-700 bg-slate-900 p-6">
            <h2 className="text-xl font-semibold mb-2">Job Scraping</h2>
            <p className="text-slate-400">
              Connect to job portals, normalize openings, and maintain a centralized pipeline.
            </p>
          </div>
          <div className="rounded-3xl border border-slate-700 bg-slate-900 p-6">
            <h2 className="text-xl font-semibold mb-2">AI Match & Outreach</h2>
            <p className="text-slate-400">
              Analyze roles against your profile and generate personalized recruiter outreach.
            </p>
          </div>
        </div>
      </div>
    </main>
  )
}
