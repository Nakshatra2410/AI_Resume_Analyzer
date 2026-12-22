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
                    {result.ats_score}/100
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

            <div className="suggestions-section">
                <h3>Improvement Suggestions</h3>
                {result.suggestions.map((suggestion, index) => (
                    <p key={index}>{suggestion}</p>
                ))}
            </div>

            
        </section>
    );
}

export default AnalysisResult;