import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Progress } from "@/components/ui/progress";
import { Badge } from "@/components/ui/badge";
import { CheckCircle2, XCircle, Info } from "lucide-react";

export default function AnalysisCard({ result, isLoading }) {
    if (isLoading) {
        return (
            <Card className="h-full rounded-xl shadow-sm border bg-card">
                <CardContent className="flex flex-col items-center justify-center h-full text-muted-foreground opacity-70 min-h-[400px]">
                    <div className="animate-pulse flex flex-col items-center">
                        <div className="h-12 w-12 rounded-full border-4 border-primary border-t-transparent animate-spin mb-4" />
                        <p>Analyzing matching keywords...</p>
                    </div>
                </CardContent>
            </Card>
        );
    }

    if (!result) {
        return (
            <Card className="h-full rounded-xl shadow-sm border bg-card">
                <CardContent className="flex flex-col items-center justify-center h-full text-muted-foreground opacity-50 min-h-[400px]">
                    <Info className="h-10 w-10 mb-3" />
                    <p>No analysis available yet.</p>
                </CardContent>
            </Card>
        );
    }

    const { match_score, matched_keywords, missing_keywords } = result;
    // Choose color based on score value
    const scoreColorClass = match_score >= 80 ? "text-emerald-500" : match_score >= 60 ? "text-amber-500" : "text-rose-500";
    const progressColorClass = match_score >= 80 ? "[&>div]:bg-emerald-500" : match_score >= 60 ? "[&>div]:bg-amber-500" : "[&>div]:bg-rose-500";

    return (
        <Card className="h-full rounded-xl shadow-sm border bg-card">
            <CardHeader className="pb-4">
                <CardTitle className="text-xl font-semibold tracking-tight">Analysis</CardTitle>
            </CardHeader>

            <CardContent className="flex flex-col space-y-8">
                {/* Match Score */}
                <div className="space-y-3 shadow-sm border rounded-xl p-5 bg-background/40">
                    <div className="flex items-center justify-between">
                        <h3 className="text-sm font-medium text-muted-foreground">Match Score</h3>
                        <span className={`text-2xl font-bold tracking-tight ${scoreColorClass}`}>
                            {match_score}%
                        </span>
                    </div>
                    <Progress value={match_score} className={`h-2.5 bg-muted ${progressColorClass}`} />
                </div>

                {/* Matched Skills */}
                <div className="space-y-3">
                    <h3 className="text-sm font-semibold flex items-center gap-2 text-emerald-600 dark:text-emerald-400">
                        <CheckCircle2 className="w-4 h-4" />
                        Matched Skills
                        <span className="text-xs font-normal text-muted-foreground ml-auto">({matched_keywords?.length || 0})</span>
                    </h3>
                    <div className="flex flex-wrap gap-2">
                        {matched_keywords?.map((skill, idx) => (
                            <Badge key={idx} variant="secondary" className="bg-emerald-100/50 text-emerald-700 dark:bg-emerald-950/50 dark:text-emerald-400 hover:bg-emerald-100 border-emerald-200 dark:border-emerald-800/60 transition-colors">
                                {skill}
                            </Badge>
                        ))}
                        {(!matched_keywords || matched_keywords.length === 0) && (
                            <span className="text-sm text-muted-foreground italic">None detected</span>
                        )}
                    </div>
                </div>

                {/* Missing Skills */}
                <div className="space-y-3">
                    <h3 className="text-sm font-semibold flex items-center gap-2 text-muted-foreground">
                        <XCircle className="w-4 h-4 opacity-70" />
                        Missing Skills
                        <span className="text-xs font-normal text-muted-foreground ml-auto">({missing_keywords?.length || 0})</span>
                    </h3>
                    <div className="flex flex-wrap gap-2">
                        {missing_keywords?.map((skill, idx) => (
                            <Badge key={idx} variant="outline" className="text-muted-foreground/80 border-border/60 bg-muted/20">
                                {skill}
                            </Badge>
                        ))}
                        {(!missing_keywords || missing_keywords.length === 0) && (
                            <span className="text-sm text-muted-foreground italic">No critical skills missing</span>
                        )}
                    </div>
                </div>
            </CardContent>
        </Card>
    );
}
