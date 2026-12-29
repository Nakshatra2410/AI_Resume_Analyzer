function AnalysisResult({ result }) {
    if (!result) {
        return null;
    }   

    return (
        <section className="analysis-result">
            <h2>Analysis Results</h2>

            <div className="score-card">
                <h3>ATS Score</h3>

                <p className="ats-score">
                    {Number(result.ats_score).toFixed(2)}
                    <span>/100</span>
                </p>

                <div className="score-progress-track">
                    <div
                        className="score-progress-fill"
                        style={{
                            width: `${Math.min(100, Math.max(0, Number(result.ats_score) || 0))}%`
                        }}
                    />
                </div>

                <p className="score-description">
                    Overall resume match score based on the provided job description.
                </p>
            </div>

            <div className="skills-section matched-skills">
                <h3>Matched Skills</h3>

                {result.matched_skills.length > 0 ? (
                    <ul>
                        {result.matched_skills.map((skill, index) => (
                            <li key={index}>{skill}</li>
                        ))}
                    </ul>
                ) : (
                    <p>No matched skills found.</p>
                )}
            </div>

            <div className="skills-section missing-skills">
                <h3>Missing Skills</h3>

                {result.missing_skills.length > 0 ? (
                    <ul>
                        {result.missing_skills.map((skill)=> (
                            <li key={skill}>{skill}</li>
                        ))}
                    </ul>
                ) : (
                    <p>No missing skills found.</p>
                )}
            </div>

            <div className="semantic-evidence-section">
                <h3>Semantic Evidence</h3>
                <p>
                    Relevant resume statements identified through semantic similarity.
                    These are supporting evidence, not confirmed skills.
                </p>

                {result.semantic_evidence?.length > 0 ? (
                    <div className="evidence-list">
                        {result.semantic_evidence.map((item, index) => (
                            <div className="evidence-card" key={`${item.required_skill}-${index}`}>
                                <h4>{item.required_skill}</h4>

                                <p>{item.evidence}</p>

                                <span>
                                    Similarity: {(item.similarity * 100).toFixed(2)}%
                                </span>
                        </div>
                    ))}
                </div>
            ) : (
                <p>No relevant semantic evidence found.</p>
            )}
        </div>

            <div className="suggestions-section">
                <h3>Improvement Suggestions</h3>

                {result.suggestions?.length > 0 ? (
                    <div className="suggestions-list">
                        {result.suggestions.map((suggestion, index) => (
                            <div className="suggestion-card" key={index}>
                                <span className="suggestion-number">
                                    {index + 1}
                                </span>

                                <p>{suggestion}</p>
                            </div>
                        ))}
                </div>
            ) : (
        <p>No improvement suggestions available.</p>
    )}
</div>

            <div className="breakdown-section">
                <h3>Score Breakdown</h3>

                {result.score_breakdown && 
                    Object.entries(result.score_breakdown).map(([key, value]) => (
                        <div className="breakdown-row" key={key}>
                            <span>
                                {key.replace(/_score$/, "")
                                    .replace(/_/g, " ")
                                    .replace(/\b\w/g, (letter) => letter.toUpperCase())}
                            </span>
                            <strong>{Number(value).toFixed(2)}</strong>
                        </div>
                    ))}
            </div>
        </section>
    );
}

export default AnalysisResult;