import React, { useState } from "react";
import { Download, FileText, Mail } from "lucide-react";

export default function ResumePreviewCard({ result, isLoading }) {
    const [activeTab, setActiveTab] = useState("resume");

    if (isLoading) {
        return (
            <div className="glass-card h-full flex flex-col items-center justify-center min-h-[600px]">
                <div className="animate-spin h-8 w-8 border-4 border-blue-600 border-t-transparent rounded-full mb-4" />
                <p className="text-neutral-400">Generating beautiful documents...</p>
            </div>
        );
    }

    if (!result || !result.pdf_path) {
        return (
            <div className="glass-card h-full flex flex-col items-center justify-center min-h-[600px] text-neutral-500">
                <FileText className="w-12 h-12 mb-3 opacity-40" />
                <p>Generated documents will appear here.</p>
            </div>
        );
    }

    const resumeFileName = result.pdf_path.split(/[\/\\]/).pop();
    const coverLetterFileName = result.cover_letter_pdf ? result.cover_letter_pdf.split(/[\/\\]/).pop() : "cover_letter.pdf";

    const hasCoverLetter = !!result.cover_letter_pdf;

    // Automatically switch back to resume if cover letter tab is active but no cover letter exists
    if (!hasCoverLetter && activeTab === "cover_letter") {
        setActiveTab("resume");
    }

    const currentPdfPath = activeTab === "resume" ? result.pdf_path : result.cover_letter_pdf;
    const currentFileName = activeTab === "resume" ? resumeFileName : coverLetterFileName;

    return (
        <div className="glass-card h-full flex flex-col overflow-hidden min-h-[600px]">
            {/* Header bar with Navigation Tabs */}
            <div className="flex items-center justify-between px-5 py-3 border-b border-white/5 bg-neutral-900/40">
                <div className="flex items-center gap-4">
                    <button
                        onClick={() => setActiveTab("resume")}
                        className={`flex items-center gap-2 text-sm font-medium transition-colors pb-1 border-b-2 ${activeTab === "resume" ? "text-blue-400 border-blue-500" : "text-neutral-400 border-transparent hover:text-neutral-300"}`}
                    >
                        <FileText className="w-4 h-4" />
                        Resume
                    </button>
                    {hasCoverLetter && (
                        <button
                            onClick={() => setActiveTab("cover_letter")}
                            className={`flex items-center gap-2 text-sm font-medium transition-colors pb-1 border-b-2 ${activeTab === "cover_letter" ? "text-blue-400 border-blue-500" : "text-neutral-400 border-transparent hover:text-neutral-300"}`}
                        >
                            <Mail className="w-4 h-4" />
                            Cover Letter
                        </button>
                    )}
                </div>

                {currentPdfPath && (
                    <a
                        href={`/${currentPdfPath.replace(/\\/g, '/')}`}
                        download={currentFileName}
                        target="_blank"
                        rel="noreferrer"
                        className="flex items-center gap-2 px-4 py-2 bg-blue-600 hover:bg-blue-700 text-white text-sm font-medium rounded-xl transition-all"
                    >
                        <Download className="w-4 h-4" />
                        Download {activeTab === "resume" ? "Resume" : "Cover Letter"}
                    </a>
                )}
            </div>

            {/* PDF viewer */}
            <div className="flex-1 relative bg-neutral-900/50">
                {currentPdfPath ? (
                    <iframe
                        src={`/${currentPdfPath.replace(/\\/g, '/')}`}
                        className="w-full h-full absolute inset-0 border-none bg-white"
                        title={activeTab === "resume" ? "Resume Preview" : "Cover Letter Preview"}
                    />
                ) : (
                    <div className="flex h-full items-center justify-center text-neutral-500">
                        <p>Document not available.</p>
                    </div>
                )}
            </div>
        </div>
    );
}
