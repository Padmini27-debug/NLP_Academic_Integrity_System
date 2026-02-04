import { useState, useEffect } from 'react';
import { ShieldCheck, AlertTriangle, CheckCircle, FileText, History, Activity } from 'lucide-react';

const API_URL = "http://localhost:8000";

export default function App() {
    const [text, setText] = useState("");
    const [loading, setLoading] = useState(false);
    const [result, setResult] = useState(null);
    const [history, setHistory] = useState([]);
    const [error, setError] = useState("");

    const fetchHistory = async () => {
        try {
            const res = await fetch(`${API_URL}/history`);
            if (res.ok) {
                const data = await res.json();
                setHistory(data);
            }
        } catch (err) {
            console.error("Failed to fetch history", err);
        }
    };

    useEffect(() => {
        fetchHistory();
    }, []);

    const handleAnalyze = async () => {
        if (!text.trim()) return;
        setLoading(true);
        setError("");
        setResult(null);

        try {
            const res = await fetch(`${API_URL}/analyze`, {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ target_text: text })
            });

            if (!res.ok) throw new Error("Analysis failed");

            const data = await res.json();
            setResult(data);
            fetchHistory(); // Refresh history
        } catch (err) {
            setError(err.message);
        } finally {
            setLoading(false);
        }
    };

    const getRiskColor = (risk) => {
        if (risk === "LOW_RISK") return "bg-green-100 text-green-800 border-green-200";
        if (risk === "MODERATE_RISK") return "bg-yellow-100 text-yellow-800 border-yellow-200";
        return "bg-red-100 text-red-800 border-red-200";
    };

    const getScoreColor = (score) => {
        if (score >= 0.8) return "text-green-600";
        if (score >= 0.5) return "text-yellow-600";
        return "text-red-600";
    };

    return (
        <div className="flex h-screen bg-gray-50 text-gray-800 font-sans">
            {/* Sidebar history */}
            <aside className="w-80 bg-white border-r border-gray-200 shadow-sm flex flex-col">
                <div className="p-6 border-b border-gray-100">
                    <h2 className="text-xl font-bold flex items-center gap-2 text-indigo-600">
                        <History className="w-5 h-5" /> Recent Analysis
                    </h2>
                </div>
                <div className="flex-1 overflow-y-auto p-4 space-y-3">
                    {history.length === 0 ? (
                        <p className="text-gray-400 text-center py-4">No history yet.</p>
                    ) : (
                        history.map((item) => (
                            <div key={item.id} className="p-3 bg-gray-50 rounded-lg border border-gray-100 hover:shadow-md transition-shadow cursor-pointer">
                                <div className="flex justify-between items-start mb-1">
                                    <span className={`text-xs font-bold px-2 py-0.5 rounded-full ${getRiskColor(item.risk_category)}`}>
                                        {item.risk_category.replace("_", " ")}
                                    </span>
                                    <span className="text-xs text-gray-400">{new Date(item.timestamp).toLocaleTimeString()}</span>
                                </div>
                                <p className="text-sm text-gray-600 line-clamp-2">{item.raw_text_snippet}</p>
                            </div>
                        ))
                    )}
                </div>
            </aside>

            {/* Main Content */}
            <main className="flex-1 overflow-y-auto">
                <div className="max-w-4xl mx-auto p-8">
                    <div className="mb-8 text-center">
                        <h1 className="text-3xl font-extrabold text-gray-900 mb-2 flex items-center justify-center gap-3">
                            <ShieldCheck className="w-10 h-10 text-indigo-600" />
                            Academic Integrity System
                        </h1>
                        <p className="text-gray-500">Advanced multi-modal style verification</p>
                    </div>

                    {/* INPUT AREA */}
                    <div className="bg-white rounded-xl shadow-lg border border-gray-100 p-6 mb-8 transition-all hover:shadow-xl">
                        <div className="mb-4">
                            <label className="block text-sm font-medium text-gray-700 mb-2 flex items-center gap-2">
                                <FileText className="w-4 h-4" /> Target Text
                            </label>
                            <textarea
                                id="target-text"
                                name="target_text"
                                className={`w-full h-48 p-4 border rounded-lg focus:ring-2 focus:ring-indigo-500 focus:border-transparent resize-y transition-all font-mono text-sm
                                    ${loading ? 'bg-gray-100 text-gray-400 border-gray-200' : 'bg-white border-gray-300'}
                                `}
                                placeholder="Paste the academic text you wish to analyze here..."
                                value={text}
                                onChange={(e) => setText(e.target.value)}
                                disabled={loading}
                                autoFocus
                            />
                        </div>

                        <button
                            onClick={handleAnalyze}
                            disabled={loading || !text}
                            className={`w-full py-3 rounded-lg font-bold text-white shadow-md transition-all flex items-center justify-center gap-2
                ${loading || !text ? 'bg-gray-300 cursor-not-allowed' : 'bg-indigo-600 hover:bg-indigo-700 hover:scale-[1.01]'}`}
                        >
                            {loading ? (
                                <>
                                    <Activity className="w-5 h-5 animate-spin" /> Analyzing...
                                </>
                            ) : (
                                <>
                                    <CheckCircle className="w-5 h-5" /> Check Integrity
                                </>
                            )}
                        </button>
                        {error && <p className="mt-4 text-red-500 text-center font-medium">{error}</p>}
                    </div>

                    {/* RESULTS AREA */}
                    {result && (
                        <div className="bg-white rounded-xl shadow-lg border border-gray-100 p-8 animate-fade-in-up">
                            <div className="flex flex-col md:flex-row items-center justify-between mb-8 border-b border-gray-100 pb-8">

                                {/* Score Gauge (Simplified as text/circle) */}
                                <div className="text-center md:text-left mb-6 md:mb-0">
                                    <h3 className="text-sm uppercase tracking-wide text-gray-400 font-bold mb-1">Integrity Score</h3>
                                    <div className={`text-6xl font-black ${getScoreColor(result.integrity_score)}`}>
                                        {(result.integrity_score * 100).toFixed(0)}
                                        <span className="text-2xl text-gray-400 font-medium">%</span>
                                    </div>
                                </div>

                                {/* Risk Badge & Mode */}
                                <div className="text-center md:text-right">
                                    <div className={`inline-flex items-center gap-2 px-4 py-2 rounded-full text-lg font-bold border ${getRiskColor(result.risk_category)} mb-2`}>
                                        <AlertTriangle className="w-5 h-5" />
                                        {result.risk_category.replace("_", " ")}
                                    </div>
                                    <p className="text-sm text-gray-400">Mode: <span className="font-mono text-indigo-500">{result.mode}</span></p>
                                </div>
                            </div>

                            {/* Explanations */}
                            <div className="space-y-4">
                                <h3 className="font-bold text-gray-800 flex items-center gap-2">
                                    <Activity className="w-5 h-5 text-indigo-500" /> Analysis Findings
                                </h3>
                                <ul className="space-y-3">
                                    {result.explanations.map((exp, idx) => (
                                        <li key={idx} className="flex items-start gap-3 p-3 bg-indigo-50 rounded-lg text-indigo-900 text-sm">
                                            <span className="mt-1 block w-1.5 h-1.5 rounded-full bg-indigo-500 flex-shrink-0" />
                                            {exp}
                                        </li>
                                    ))}
                                </ul>
                            </div>
                        </div>
                    )}
                </div>
            </main>
        </div>
    );
}
