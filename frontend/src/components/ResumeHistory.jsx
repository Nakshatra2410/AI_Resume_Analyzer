import { useEffect, useState } from "react"
import { getMyResumes } from "../services/api"

function ResumeHistory({ token, refreshTrigger }) {
    const [resumes, setResumes] = useState([])
    const [loading, setLoading] = useState(true)
    const [error, setError] = useState('')

    useEffect(() => {
        async function fetchResumes() {
            setLoading(true)
            setError('')

            try {
                const data = await getMyResumes(token)
                setResumes(data.resumes || [])
            } catch (err) {
                setError(err.message || 'Unable to load resumes.')
            } finally {
                setLoading(false)
            }
        }

        fetchResumes()
    }, [token, refreshTrigger])

    function formatDate(dateString) {
        return new Date(dateString).toLocaleString('en-IN', {
            day: 'numeric',
            month: 'short',
            year: 'numeric',
            hour: '2-digit',
            minute: '2-digit',
        })
    }

    return (
        <section className="history-section">
            <div className="history-heading">
                <div>
                    <h2>Your Resume History</h2>
                    <p className="text-muted">
                        Keep track of your uploaded resumes.
                    </p>
                </div>

                <span className="resume-count">
                    {resumes.length} {resumes.length === 1 ? 'Resume' : 'Resumes'}
                </span>
            </div>

            {loading && (
                <p className="text-muted">Loading your resumes...</p>
            )}

            {error && (
                <p className="upload-error" role="alert">{error}</p>
            )}

            {!loading && !error && resumes.length === 0 && (
                <div className="history-empty">
                    <div className="upload-icon">📂</div>
                    <h3>No resumes uploaded yet</h3>
                    <p className="text-muted">
                        Upload your first resume to get started.
                    </p>
                </div>
            )}

            {!loading && !error && resumes.length > 0 && (
                <div className="reusume-list">
                    {resumes.map((resume) => (
                        <div className="resume-history-card" key={resume.resume_id}>
                            <div className="resume-file-icon">📄</div>
                            <div className="resume-info">
                                <h3>{resume.file_name}</h3>
                                <p className="text-muted">
                                    Uploaded on {formatDate(resume.uploaded_at)}
                                </p>
                            </div>

                            <span className="resume-status">
                                Uploaded
                            </span>
                        </div>
                    ))}
                </div>
            )}
        </section>
    )
}

export default ResumeHistory