import { useEffect, useState } from "react"
import { getMyResumes, deleteResume } from "../services/api"

function ResumeHistory({ token, refreshTrigger, onDeleteSuccess }) {
    const [resumes, setResumes] = useState([])
    const [loading, setLoading] = useState(true)
    const [error, setError] = useState('')
    const [deletingId, setDeletingId] = useState(null)
    const [deleteError, setDeleteError] = useState('')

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

    async function handleDeleteResume(resumeId, filename) {
        const confirmed = window.confirm(
            `Are you sure you want to delete "${filename}"?\n\n` +
            `This will also permanently delete all analyses associated with this resume.`
        )

        if (!confirmed) {
            return
        }

        setDeletingId(resumeId)
        setDeleteError('')

        try {
            await deleteResume(resumeId, token)

            setResumes((previous) =>
                previous.filter((resume) => resume.resume_id !== resumeId)
            )

            onDeleteSuccess()
        } catch (err) {
            setDeleteError(err.message || 'Unable to delete resume.')
        } finally {
            setDeletingId(null)
        }
    }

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

            {deleteError && (
                <p className="upload-error" role="alert">
                    {deleteError}
                </p>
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
                <div className="resume-list">
                    {resumes.map((resume) => (
                        <div className="resume-history-card" key={resume.resume_id}>
                            <div className="resume-file-icon">📄</div>
                            <div className="resume-info">
                                <h3>{resume.filename}</h3>
                                <p className="text-muted">
                                    Uploaded on {formatDate(resume.uploaded_at)}
                                </p>
                            </div>

                            <div className="resume-actions">
                                <span className="resume-status">
                                    Uploaded
                                </span>

                                <button
                                    className="btn-delete"
                                    onClick={() => handleDeleteResume(
                                        resume.resume_id,
                                        resume.filename
                                    )}
                                    disabled={deletingId === resume.resume_id}
                                >
                                    {deletingId === resume.resume_id
                                        ? 'Deleting...'
                                        : 'Delete'}
                                </button>
                            </div>
                        </div>
                    ))}
                </div>
            )}
        </section>
    )
}

export default ResumeHistory