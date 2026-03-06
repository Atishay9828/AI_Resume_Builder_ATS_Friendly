import { ThemeToggle } from "./ThemeToggle";

export default function Header() {
    return (
        <header className="flex flex-col md:flex-row items-start md:items-center justify-between pb-6 border-b border-border/40">
            <div className="space-y-1">
                <h1 className="text-3xl font-bold tracking-tight bg-gradient-to-r from-neutral-900 to-neutral-500 dark:from-neutral-100 dark:to-neutral-500 bg-clip-text text-transparent">
                    AI Resume Generator
                </h1>
                <p className="text-sm font-medium text-muted-foreground/80">
                    Paste a job description to instantly generate a tailored ATS resume.
                </p>
            </div>
            <div className="mt-4 md:mt-0 flex items-center space-x-4">
                <ThemeToggle />
            </div>
        </header>
    );
}
