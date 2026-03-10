import { CheckCircle2, XCircle, Info } from "lucide-react";

export default function AnalysisCard({ result, isLoading }) {
    if (isLoading) {
        return (
            <div className="glass-card p-6 flex flex-col items-center justify-center min-h-[400px]">
                <div className="animate-spin h-8 w-8 border-4 border-blue-600 border-t-transparent rounded-full mb-4" />
                <p className="text-neutral-400">Analyzing matching keywords...</p>
            </div>
        );
    }

    if (!result) {
        return (
            <div className="glass-card p-6 flex flex-col items-center justify-center min-h-[400px] text-neutral-500">
                <Info className="h-10 w-10 mb-3 opacity-50" />
                <p>No analysis available yet.</p>
            </div>
        );
    }

    const { match_score, matched_keywords, missing_keywords, graph_matches } = result;
    const confPct = Math.max(0, Math.min(100, Number(match_score))) / 100;

    return (
        <div className="glass-card p-6">
            <h2 className="text-lg font-semibold text-white mb-5">Analysis</h2>

            {/* Match Score */}
            <div className="rounded-xl p-4 mb-6" style={{ background: "rgba(255,255,255,0.03)", border: "1px solid rgba(255,255,255,0.06)" }}>
                <div className="flex items-center justify-between mb-3">
                    <span className="text-sm text-neutral-400">Match Score</span>
                    <span className={`text-2xl font-bold tracking-tight ${match_score >= 80 ? "text-emerald-400" : match_score >= 60 ? "text-amber-400" : "text-rose-400"
                        }`}>
                        {match_score}%
                    </span>
                </div>
                <div className="w-full h-2 rounded-full bg-white/5 overflow-hidden">
                    <div
                        className="h-2 rounded-full transition-all duration-500 ease-out"
                        style={{
                            width: `${confPct * 100}%`,
                            background: "linear-gradient(90deg, rgba(255,215,0,0.95), rgba(255,110,180,0.9))",
                            boxShadow: "0 6px 24px rgba(255,110,180,0.06)",
                        }}
                    />
                </div>
            </div>

            {/* Matched Skills */}
            <div className="mb-5">
                <h3 className="text-sm font-semibold flex items-center gap-2 text-emerald-400 mb-3">
                    <CheckCircle2 className="w-4 h-4" />
                    Matched Skills
                    <span className="text-xs font-normal text-neutral-500 ml-auto">({matched_keywords?.length || 0})</span>
                </h3>
                <div className="flex flex-wrap gap-2">
                    {matched_keywords?.map((skill, idx) => (
                        <span
                            key={idx}
                            className="px-3 py-1 text-xs font-medium rounded-full bg-emerald-500/15 text-emerald-400 ring-1 ring-emerald-500/30"
                        >
                            {skill}
                        </span>
                    ))}
                    {(!matched_keywords || matched_keywords.length === 0) && (
                        <span className="text-sm text-neutral-500 italic">None detected</span>
                    )}
                </div>
            </div>

            {/* Graph Matches (fuzzy / related skills) */}
            {graph_matches && graph_matches.length > 0 && (
                <div className="mb-5">
                    <h3 className="text-sm font-semibold flex items-center gap-2 text-amber-400 mb-3">
                        <Info className="w-4 h-4" />
                        Related Skills
                        <span className="text-xs font-normal text-neutral-500 ml-auto">({graph_matches.length})</span>
                    </h3>
                    <div className="flex flex-wrap gap-2">
                        {graph_matches.map((gm, idx) => (
                            <span
                                key={idx}
                                className="px-3 py-1 text-xs font-medium rounded-full bg-amber-500/15 text-amber-400 ring-1 ring-amber-500/30"
                                title={`JD wants "${gm.job_skill}" → your profile has "${gm.resume_skill}"`}
                            >
                                {gm.job_skill} ← {gm.resume_skill}
                            </span>
                        ))}
                    </div>
                </div>
            )}

            {/* Missing Skills */}
            <div>
                <h3 className="text-sm font-semibold flex items-center gap-2 text-neutral-400 mb-3">
                    <XCircle className="w-4 h-4 opacity-70" />
                    Missing Skills
                    <span className="text-xs font-normal text-neutral-500 ml-auto">({missing_keywords?.length || 0})</span>
                </h3>
                <div className="flex flex-wrap gap-2">
                    {missing_keywords?.map((skill, idx) => (
                        <span
                            key={idx}
                            className="px-3 py-1 text-xs rounded-full bg-white/5 text-neutral-400 ring-1 ring-white/10"
                        >
                            {skill}
                        </span>
                    ))}
                    {(!missing_keywords || missing_keywords.length === 0) && (
                        <span className="text-sm text-neutral-500 italic">No critical skills missing</span>
                    )}
                </div>
            </div>
        </div>
    );
}
