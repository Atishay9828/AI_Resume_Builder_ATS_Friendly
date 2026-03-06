import { useState } from "react";
import { Button } from "@/components/ui/button";
import { Textarea } from "@/components/ui/textarea";
import { Input } from "@/components/ui/input";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Loader2 } from "lucide-react";

export default function JobInputCard({ onGenerate, isLoading }) {
    const [jobTitle, setJobTitle] = useState("");
    const [jobDescription, setJobDescription] = useState("");

    const handleSubmit = (e) => {
        e.preventDefault();
        if (!jobDescription.trim() || !jobTitle.trim()) return;
        onGenerate(jobDescription, jobTitle);
    };

    return (
        <Card className="h-full rounded-xl shadow-sm border bg-card text-card-foreground">
            <CardHeader className="pb-4">
                <CardTitle className="text-xl font-semibold tracking-tight">Job Requirements</CardTitle>
            </CardHeader>
            <CardContent className="flex flex-col h-[calc(100%-4.5rem)] gap-4">
                <form onSubmit={handleSubmit} className="flex flex-col flex-1 gap-4 h-full">
                    <Input
                        placeholder="Target Job Title (e.g. Data Analyst)"
                        value={jobTitle}
                        onChange={(e) => setJobTitle(e.target.value)}
                        disabled={isLoading}
                        required
                        className="bg-background/50 focus-visible:ring-1 border-input"
                    />
                    <Textarea
                        placeholder="Paste your target job description here (e.g., We are looking for a Data Analyst with experience in Python...)"
                        className="flex-1 resize-none h-full min-h-[300px] bg-background/50 focus-visible:ring-1 border-input"
                        value={jobDescription}
                        onChange={(e) => setJobDescription(e.target.value)}
                        disabled={isLoading}
                        required
                    />
                    <Button
                        type="submit"
                        size="lg"
                        className="w-full font-medium transition-all"
                        disabled={isLoading || !jobDescription.trim() || !jobTitle.trim()}
                    >
                        {isLoading ? (
                            <>
                                <Loader2 className="mr-2 h-4 w-4 animate-spin" />
                                Generating Resume...
                            </>
                        ) : (
                            "Generate Resume"
                        )}
                    </Button>
                </form>
            </CardContent>
        </Card>
    );
}
