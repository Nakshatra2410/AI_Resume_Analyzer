import { useRef, useState } from "react";
import { uploadResume } from "../services/api";

function ResumeUpload({ token, onUploadSuccess }) {
    const [selectedFile, setSelectedFile] = useState(null)
    const [error, setError] = useState('')
    const [success, setSuccess] = useState('')
    const [uploading, setUploading] = useState(false)

    const fileInputRef = useRef(null)

    function handleFileChange(event) {
        const file = event.target.files[0]

        if(!file) return

        setError('')
        setSuccess('')
        setSelectedFile(null)

        if(file.type !== 'application/pdf' && !file.name.toLowerCase().endsWith('.pdf')) {
            setError('Please select a PDF file.')
            event.target.value = ''
            return
        }

        if(file.size===0) {
            setError('The selected file is empty.')
            event.target.value = ''
            return
        }

        if(file.size > 5*1024*1024) {
            setError('File size must be 5MB or less.')
            event.target.value = ''
            return
        }

        setSelectedFile(file)
    }

    function removeFile() {
        setSelectedFile(null)
        setError('')
        setSuccess('')

        if(fileInputRef.current) {
            fileInputRef.current.value = ''
        }
    }

    async function handleUpload() {
        if(!selectedFile || uploading) return

        setUploading(true)
        setError('')
        setSuccess('')

        try {
            const result = await uploadResume(selectedFile, token)
            onUploadSuccess?.()

            setSuccess(
                result.message || 'Resume uploaded successfully!'
            )

            setSelectedFile(null)
            fileInputRef.current.value = ''
        } catch(err) {
            setError(err.message || 'Resume upload failed.')
        } finally {
            setUploading(false)
        }
    }

    function formatFileSize(bytes) {
        if (bytes < 1024) {
            return `${bytes} bytes`;
        }

        if (bytes < 1024 * 1024) {
            return `${(bytes / 1024).toFixed(1)} KB`;
        }

        return `${(bytes / (1024 * 1024)).toFixed(2)} MB`;
    }

    return (
        <section className="upload-section" id="upload">
            <div className="upload-heading">
                <span className="hero-badge">✦ Get Started</span>
                <h2>Let's analyze your resume.</h2>
                <p className="text-muted">
                    Upload your resume and take the first step
                    towards your next opportunity.
                </p>
            </div>

            <div className="upload-box">
                <div className="upload-icon">📄</div>

                <h3>Upload your resume</h3>

                <p className="text-muted">
                    Choose a PDF file from your device.
                </p>

                <input ref={fileInputRef} type="file" accept=".pdf,application/pdf" onChange={handleFileChange} hidden id="resume-file" />

                <button className="btn-primary" onClick={() => fileInputRef.current?.click()} disabled={uploading}>Choose PDF</button>

                <p className="upload-note">
                    PDF only · Maximum size: 5 MB
                </p>

                {error && (
                    <p className="upload-error" role="alert">
                        {error}
                    </p>
                )}

                {success && (
                    <p className="auth-success" role="status">
                        {success}
                    </p>
                )}

                {selectedFile && (
                    <div className="selected-file">
                        <div>
                            <strong>{selectedFile.name}</strong>
                            <p className="text-muted">
                                {formatFileSize(selectedFile.size)}
                            </p>
                        </div>

                        <button className="remove-button" type="button" onClick={removeFile} disabled={uploading}>
                            ✕
                        </button>
                    </div>
                )}

                {selectedFile && (
                    <button className="btn-primary upload-submit" type="button" onClick={handleUpload} disabled={uploading} aria-busy={uploading}>
                        {uploading ? 'Uploading...' : 'Upload Resume →'}
                    </button>
                )}
            </div>
        </section>
    )
}

export default ResumeUpload