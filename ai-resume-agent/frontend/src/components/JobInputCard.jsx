import { useState } from "react";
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
        <div className="glass-card p-6 h-full flex flex-col">
            <h2 className="text-lg font-semibold text-white mb-4">Job Requirements</h2>

            <form onSubmit={handleSubmit} className="flex flex-col flex-1 gap-4">
                <input
                    type="text"
                    placeholder="Target Job Title (e.g. Data Analyst)"
                    value={jobTitle}
                    onChange={(e) => setJobTitle(e.target.value)}
                    disabled={isLoading}
                    required
                    className="w-full px-4 py-3 rounded-xl bg-neutral-900 border border-neutral-700 text-neutral-200
                               placeholder:text-neutral-500 focus:outline-none focus:ring-2 focus:ring-blue-500 transition"
                />
                <textarea
                    placeholder="Paste your target job description here (e.g., We are looking for a Data Analyst with experience in Python...)"
                    value={jobDescription}
                    onChange={(e) => setJobDescription(e.target.value)}
                    disabled={isLoading}
                    required
                    className="flex-1 w-full px-4 py-3 rounded-xl bg-neutral-900 border border-neutral-700 text-neutral-200
                               placeholder:text-neutral-500 focus:outline-none focus:ring-2 focus:ring-blue-500 resize-none min-h-[260px] transition"
                />
                <button
                    type="submit"
                    disabled={isLoading || !jobDescription.trim() || !jobTitle.trim()}
                    className="w-full px-6 py-3 bg-blue-600 hover:bg-blue-700 disabled:opacity-50 disabled:cursor-not-allowed
                               text-white font-medium rounded-xl transition-all flex items-center justify-center gap-2"
                >
                    {isLoading ? (
                        <>
                            <Loader2 className="h-4 w-4 animate-spin" />
                            Generating Resume...
                        </>
                    ) : (
                        "Generate Resume"
                    )}
                </button>
            </form>
        </div>
    );
}
