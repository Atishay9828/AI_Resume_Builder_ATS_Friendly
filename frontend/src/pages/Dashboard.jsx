import { useState } from "react";
import Header from "@/components/Header";
import JobInputCard from "@/components/JobInputCard";
import AnalysisCard from "@/components/AnalysisCard";
import ResumePreviewCard from "@/components/ResumePreviewCard";
import { generateResume } from "@/api/resumeApi";

export default function Dashboard() {
    const [isLoading, setIsLoading] = useState(false);
    const [result, setResult] = useState(null);
    const [error, setError] = useState("");

    const handleGenerate = async (jobDescription, jobTitle) => {
        setIsLoading(true);
        setError("");
        try {
            const data = await generateResume(jobDescription, jobTitle);
            setResult(data);
        } catch (err) {
            setError(err.message || "An unexpected error occurred.");
        } finally {
            setIsLoading(false);
        }
    };

    return (
        <div className="min-h-screen bg-neutral-950 text-neutral-200 font-sans antialiased">
            <Header />

            <div className="max-w-[1400px] mx-auto w-full px-6 py-8 flex flex-col gap-6">
                {error && (
                    <div className="p-4 rounded-xl text-center font-medium text-rose-400"
                        style={{ background: "rgba(244,63,94,0.08)", border: "1px solid rgba(244,63,94,0.2)" }}>
                        {error}
                    </div>
                )}

                <main className="grid grid-cols-1 lg:grid-cols-12 gap-6 items-start">
                    {/* Left Column: Input Panel & Analysis */}
                    <div className="col-span-1 lg:col-span-5 flex flex-col gap-6 h-full">
                        <div className="flex-1 min-h-[400px]">
                            <JobInputCard onGenerate={handleGenerate} isLoading={isLoading} />
                        </div>
                        <div className="min-h-[300px]">
                            <AnalysisCard result={result} isLoading={isLoading} />
                        </div>
                    </div>

                    {/* Right Column: PDF Viewer */}
                    <div className="col-span-1 lg:col-span-7 h-full min-h-[600px] lg:min-h-[800px]">
                        <ResumePreviewCard result={result} isLoading={isLoading} />
                    </div>
                </main>
            </div>
        </div>
    );
}
