import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { CheckCircle2, XCircle } from "lucide-react";

export default function MatchAnalysis({ result }) {
    if (!result) {
        return (
            <div className="w-full h-full flex flex-col space-y-4">
                <h2 className="text-lg font-semibold border-b pb-2">2. Analysis Panel</h2>
                <div className="flex-1 flex items-center justify-center text-neutral-400 border border-dashed rounded-lg">
                    No analysis available yet.
                </div>
            </div>
        );
    }

    const { match_score, matched_keywords, missing_keywords } = result;

    return (
        <div className="w-full h-full flex flex-col space-y-4">
            <h2 className="text-lg font-semibold border-b pb-2">2. Analysis Panel</h2>

            <Card className="flex flex-col flex-1 overflow-hidden border-none shadow-none">
                <CardHeader className="px-0 pt-0 pb-4">
                    <CardTitle className="text-2xl font-bold flex items-center gap-2">
                        Match Score:
                        <span className={match_score >= 80 ? "text-green-600" : match_score >= 60 ? "text-yellow-600" : "text-red-600"}>
                            {match_score}%
                        </span>
                    </CardTitle>
                </CardHeader>
                <CardContent className="px-0 flex-1 overflow-y-auto space-y-6">
                    <div>
                        <h3 className="text-sm font-semibold flex items-center gap-2 mb-3 text-green-700">
                            <CheckCircle2 className="w-4 h-4" />
                            Matched Skills ({matched_keywords?.length || 0})
                        </h3>
                        <div className="flex flex-wrap gap-2">
                            {matched_keywords?.map((skill, idx) => (
                                <span key={idx} className="bg-green-100 text-green-800 text-xs px-2 py-1 rounded-full">
                                    {skill}
                                </span>
                            ))}
                            {(!matched_keywords || matched_keywords.length === 0) && (
                                <span className="text-sm text-neutral-500 italic">None detected</span>
                            )}
                        </div>
                    </div>

                    <div>
                        <h3 className="text-sm font-semibold flex items-center gap-2 mb-3 text-red-700">
                            <XCircle className="w-4 h-4" />
                            Missing Skills ({missing_keywords?.length || 0})
                        </h3>
                        <div className="flex flex-wrap gap-2">
                            {missing_keywords?.map((skill, idx) => (
                                <span key={idx} className="bg-red-100 text-red-800 text-xs px-2 py-1 rounded-full">
                                    {skill}
                                </span>
                            ))}
                            {(!missing_keywords || missing_keywords.length === 0) && (
                                <span className="text-sm text-neutral-500 italic">No critical skills missing</span>
                            )}
                        </div>
                    </div>
                </CardContent>
            </Card>
        </div>
    );
}
