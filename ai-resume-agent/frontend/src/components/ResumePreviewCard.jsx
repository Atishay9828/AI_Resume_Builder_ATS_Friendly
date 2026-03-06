import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Download, FileText } from "lucide-react";

export default function ResumePreviewCard({ result, isLoading }) {
    if (isLoading) {
        return (
            <Card className="h-full rounded-xl shadow-sm border bg-card flex flex-col min-h-[600px]">
                <CardContent className="flex-1 flex flex-col items-center justify-center text-muted-foreground opacity-70">
                    <div className="animate-pulse flex flex-col items-center">
                        <FileText className="w-12 h-12 mb-4 opacity-50" />
                        <p>Generating beautiful PDF...</p>
                    </div>
                </CardContent>
            </Card>
        );
    }

    if (!result || !result.pdf_path) {
        return (
            <Card className="h-full rounded-xl shadow-sm border bg-card flex flex-col min-h-[600px]">
                <CardContent className="flex-1 flex flex-col items-center justify-center text-muted-foreground opacity-50">
                    <FileText className="w-12 h-12 mb-3" />
                    <p>Generated resume will appear here.</p>
                </CardContent>
            </Card>
        );
    }

    // Determine file name from path
    const fileName = result.pdf_path.split(/[\/\\]/).pop();

    return (
        <Card className="h-full flex flex-col rounded-xl shadow-sm border bg-card overflow-hidden min-h-[600px]">
            <CardHeader className="flex flex-row items-center justify-between pb-3 pt-4 px-4 bg-muted/30 border-b">
                <CardTitle className="text-sm font-semibold text-muted-foreground flex items-center">
                    <FileText className="w-4 h-4 mr-2" />
                    Resume Preview
                </CardTitle>
                <Button variant="default" size="sm" className="shadow-sm transition-all" asChild>
                    <a href={`/${result.pdf_path.replace(/\\/g, '/')}`} download={fileName} target="_blank" rel="noreferrer">
                        <Download className="w-4 h-4 mr-2" />
                        Download Resume
                    </a>
                </Button>
            </CardHeader>

            <div className="flex-1 overflow-hidden bg-neutral-100/50 dark:bg-neutral-900/50 p-0 m-0 relative">
                <iframe
                    src={`/${result.pdf_path.replace(/\\/g, '/')}`}
                    className="w-full h-full absolute inset-0 border-none bg-white"
                    title="Resume Preview"
                />
            </div>
        </Card>
    );
}
