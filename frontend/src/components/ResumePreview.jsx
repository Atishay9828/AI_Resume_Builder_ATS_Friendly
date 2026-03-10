import { Button } from "@/components/ui/button";
import { Download, FileText } from "lucide-react";

export default function ResumePreview({ result }) {
    if (!result || !result.pdf_path) {
        return (
            <div className="w-full h-full flex flex-col space-y-4">
                <h2 className="text-lg font-semibold border-b pb-2">3. Resume Output</h2>
                <div className="flex-1 flex flex-col items-center justify-center text-neutral-400 border border-dashed rounded-lg p-6 text-center">
                    <FileText className="w-12 h-12 mb-2 opacity-50" />
                    <p>Generated resume will appear here.</p>
                </div>
            </div>
        );
    }

    // Determine file name from path
    const fileName = result.pdf_path.split(/[\/\\]/).pop();

    return (
        <div className="w-full h-full flex flex-col space-y-4">
            <div className="flex items-center justify-between border-b pb-2">
                <h2 className="text-lg font-semibold">3. Resume Output</h2>
                <Button variant="outline" size="sm" asChild>
                    <a href={`/${result.pdf_path.replace(/\\/g, '/')}`} download={fileName} target="_blank" rel="noreferrer">
                        <Download className="w-4 h-4 mr-2" />
                        Download PDF
                    </a>
                </Button>
            </div>

            <div className="flex-1 bg-neutral-100 rounded-lg overflow-hidden border">
                {/* Served via custom Vite middleware */}
                <iframe
                    src={`/${result.pdf_path.replace(/\\/g, '/')}`}
                    className="w-full h-full border-none"
                    title="Resume Preview"
                />
            </div>
        </div>
    );
}
