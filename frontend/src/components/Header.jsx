export default function Header() {
    return (
        <header className="w-full backdrop-blur-xl bg-black/40 border-b border-white/10 sticky top-0 z-50">
            <div className="max-w-[1400px] mx-auto flex items-center justify-between h-16 px-6">
                <div>
                    <h1 className="text-xl font-bold text-white tracking-tight">
                        AI Resume Generator
                    </h1>
                    <p className="text-xs text-gray-400 mt-0.5">
                        Paste a job description to instantly generate a tailored ATS resume.
                    </p>
                </div>
                <button
                    onClick={() => {
                        document.documentElement.classList.toggle("dark");
                    }}
                    className="px-3 py-1 text-sm rounded-full bg-white/10 hover:bg-white/20 transition"
                >
                    🌙 Dark
                </button>
            </div>
        </header>
    );
}
