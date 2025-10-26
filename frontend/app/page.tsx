import AnalyzerForm from "@/components/AnalyzerForm";

export default function Page() {
  return (
    <main className="min-h-screen p-6">
      <div className="max-w-5xl mx-auto">
        <AnalyzerForm />
        <div className="text-center text-xs text-slate-500 mt-6">
          Built with Next.js • Connects to MCP Server at <code>http://localhost:8000</code>
        </div>
      </div>
    </main>
  );
}
