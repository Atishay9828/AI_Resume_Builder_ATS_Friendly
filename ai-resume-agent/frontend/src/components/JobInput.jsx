import { useState } from "react";
import { Button } from "@/components/ui/button";
import { Textarea } from "@/components/ui/textarea";

export default function JobInput({ onGenerate, isLoading }) {
    const [jobDescription, setJobDescription] = useState("");

    const handleSubmit = (e) => {
        e.preventDefault();
        if (!jobDescription.trim()) return;
        onGenerate(jobDescription);
    };

    return (
        <div className="w-full h-full flex flex-col space-y-4">
            <h2 className="text-lg font-semibold border-b pb-2">1. Job Description Input</h2>
            <p className="text-sm text-neutral-500">Paste the target job description below:</p>
            <form onSubmit={handleSubmit} className="flex flex-col flex-1 gap-4">
                <Textarea
                    placeholder="e.g. Seeking a Data Analyst with experience in Python, Pandas, SQL..."
                    className="flex-1 resize-none h-full min-h-[300px]"
                    value={jobDescription}
                    onChange={(e) => setJobDescription(e.target.value)}
                    disabled={isLoading}
                />
                <Button
                    type="submit"
                    disabled={isLoading || !jobDescription.trim()}
                    className="w-full"
                >
                    {isLoading ? "Generating Resume..." : "Generate Resume"}
                </Button>
            </form>
        </div>
    );
}
