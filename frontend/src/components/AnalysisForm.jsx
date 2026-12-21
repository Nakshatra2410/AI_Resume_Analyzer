import { useEffect, useState } from "react";
import { getMyResumes, createAnalysis } from "../services/api";

function AnalysisForm({ token, refreshTrigger, onAnalysisComplete }) {
    const [resumes, setResumes] = useState([]);
    const [resumeId, setResumeId] = useState('');
    const [jobDescription, setJobDescription] = useState('');
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState('');

    useEffect(() => {
        async function loadResumes() {
            try {
                const data = await getMyResumes(token);
                setResumes(data.resumes);
            } catch (err) {
                setError(err.message);
            }
        }

        if (token) {
            loadResumes();
        }
    }, [token, refreshTrigger]);

    async function handleAnalyze(event) {
        event.preventDefault();
        setError("");

        if(!resumeId || !jobDescription.trim()) {
            setError("Select a resume and enter a job description.");
            return;
        }

        setLoading(true);

        try {
            const result = await createAnalysis(
                Number(resumeId),
                jobDescription.trim(),
                token
            );

            onAnalysisComplete?.(result);
        } catch(err) {
            setError(err.message);
        } finally {
            setLoading(false);
        }
    }

    return (
        <section className="analysis-form">
            <h2>Analyze Resume</h2>

            <form onSubmit={handleAnalyze}>
                <label htmlFor="resume-select">Select Resume</label>

                <select id="resume-select" value={resumeId} onChange={(event) => setResumeId(event.target.value)} required>
                    <option value="">Choose a resume</option>
                    {resumes.map((resume) => (
                        <option key={resume.resume_id} value={resume.resume_id}>
                            {resume.filename}
                        </option>
                    ))}
                </select>

                <label htmlFor="job-description">
                    Job Description
                </label>

                <textarea id="job-description" rows={8} placeholder="Paste the job description here..." value={jobDescription} onChange={(event) => setJobDescription(event.target.value)} required />

                <button type="submit" disabled={loading || resumes.length === 0}>
                    {loading ? "Analyzing..." : "Analyze"}
                </button>
            </form>

            {error && <p className="error-message">{error}</p>}
        </section>
    )
}

export default AnalysisForm;