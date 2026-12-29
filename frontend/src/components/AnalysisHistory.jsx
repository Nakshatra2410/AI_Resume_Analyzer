
import { useEffect, useState } from "react";
import { getMyAnalyses, getAnalysisById } from "../services/api";

function AnalysisHistory({ token, refreshTrigger, onViewAnalysis }) {
    const [analyses, setAnalyses] = useState([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState("");
    const [viewingAnalysisId, setViewingAnalysisId] = useState(null);
    const [detailsError, setDetailsError] = useState("");

    useEffect(() => {
        async function loadAnalyses() {
            try {
                setLoading(true);
                setError("");

                const data = await getMyAnalyses(token);
                setAnalyses(data.analyses || []);
            } catch (err) {
                setError(err.message);
            } finally {
                setLoading(false);
            }
        }

        if (token) {
            loadAnalyses();
        }
    }, [token, refreshTrigger]);

    async function handleViewAnalysis(analysisId) {
        try {
            setViewingAnalysisId(analysisId);
            setDetailsError("");

            const result = await getAnalysisById(analysisId, token);

            // Map backend score field to the field expected by AnalysisResult
            onViewAnalysis({
                ...result,
                ats_score: result.skill_match_score,
            });

        } catch (err) {
            setDetailsError(err.message);
        } finally {
            setViewingAnalysisId(null);
        }
    }

    return (
        <section className="analysis-history">
            <h2>Analysis History</h2>
            {detailsError && (
                <p className="error-message">{detailsError}</p>
            )}
            <p>View your previously saved resume analyses.</p>

            {loading && <p>Loading analysis history...</p>}

            {error && <p className="error-message">{error}</p>}

            {!loading && !error && analyses.length === 0 && (
                <p>No saved analyses yet. Analyze a resume to get started!</p>
            )}

            {!loading && analyses.length > 0 && (
                <div className="analysis-history-list">
                    {analyses.map((analysis) => (
                        <div
                            className="analysis-history-card"
                            key={analysis.analysis_id}
                        >
                            <div>
                                <h3>{analysis.resume_filename || "Resume Analysis"}</h3>

                                <p>
                                    Analyzed on:{" "}
                                    {analysis.created_at
                                        ? new Date(analysis.created_at).toLocaleString()
                                        : "Date unavailable"}
                                </p>

                                <p>
                                    ATS Score:{" "}
                                    <strong>
                                        {Number(analysis.skill_match_score).toFixed(2)}/100
                                    </strong>
                                </p>

                                <p>
                                    Matched Skills: {analysis.matched_skills?.length || 0}
                                    {" | "}
                                    Missing Skills: {analysis.missing_skills?.length || 0}
                                </p>
                            </div>

                            <button
                                type="button"
                                disabled={viewingAnalysisId === analysis.analysis_id}
                                onClick={() => handleViewAnalysis(analysis.analysis_id)}
                            >
                                {viewingAnalysisId === analysis.analysis_id
                                    ? "Loading..."
                                    : "View Details"}
                            </button>
                        </div>
                    ))}
                </div>
            )}
        </section>
    );
}

export default AnalysisHistory;