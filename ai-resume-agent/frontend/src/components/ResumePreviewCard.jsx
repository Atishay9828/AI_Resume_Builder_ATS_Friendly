import { Download, FileText } from "lucide-react";

export default function ResumePreviewCard({ result, isLoading }) {
    if (isLoading) {
        return (
            <div className="glass-card h-full flex flex-col items-center justify-center min-h-[600px]">
                <div className="animate-spin h-8 w-8 border-4 border-blue-600 border-t-transparent rounded-full mb-4" />
                <p className="text-neutral-400">Generating beautiful PDF...</p>
            </div>
        );
    }

    if (!result || !result.pdf_path) {
        return (
            <div className="glass-card h-full flex flex-col items-center justify-center min-h-[600px] text-neutral-500">
                <FileText className="w-12 h-12 mb-3 opacity-40" />
                <p>Generated resume will appear here.</p>
            </div>
        );
    }

    const fileName = result.pdf_path.split(/[\/\\]/).pop();

    return (
        <div className="glass-card h-full flex flex-col overflow-hidden min-h-[600px]">
            {/* Header bar */}
            <div className="flex items-center justify-between px-5 py-3 border-b border-white/5">
                <div className="flex items-center gap-2 text-sm text-neutral-400">
                    <FileText className="w-4 h-4" />
                    Resume Preview
                </div>
                <a
                    href={`/${result.pdf_path.replace(/\\/g, '/')}`}
                    download={fileName}
                    target="_blank"
                    rel="noreferrer"
                    className="flex items-center gap-2 px-4 py-2 bg-blue-600 hover:bg-blue-700 text-white text-sm font-medium rounded-xl transition-all"
                >
                    <Download className="w-4 h-4" />
                    Download Resume
                </a>
            </div>

            {/* PDF viewer */}
            <div className="flex-1 relative bg-neutral-900/50">
                <iframe
                    src={`/${result.pdf_path.replace(/\\/g, '/')}`}
                    className="w-full h-full absolute inset-0 border-none bg-white"
                    title="Resume Preview"
                />
            </div>
        </div>
    );
}
