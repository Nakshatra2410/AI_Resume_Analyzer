import { useRef, useState } from "react";

function ResumeUpload() {
    const [selectedFile, setSelectedFile] = useState(null)
    const [error, setError] = useState('')
    const fileInputRef = useRef(null)

    function handileFileChange(event) {
        const file = event.target.files[0]

        if(!file) return

        setError('')

        if(file.type !== 'application/pdf') {
            setError('Please select a PDF file.')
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

        if(fileInputRef.current) {
            fileInputRef.current.value = ''
        }
    }

    function formatFileSize(bytes) {
        return (bytes/(1024*1024)).toFixed(2)+' MB'
    }

    return (
        <section className="upload-section" id="upload">
            <div className="upload-heading">
                <span className="hero-badge">✦ Get Started</span>
                <h2>Let's analyze your resume.</h2>
                <p className="text-muted">
                    Upload your resume and take the first step
                    towards your next oppurtunity.
                </p>
            </div>

            <div className="upload-box">
                <div className="upload-icon">📄</div>

                <h3>Upload your resume</h3>

                <p className="text-muted">
                    Choose a PDF file from device.
                </p>

                <input ref={fileInputRef} type="file" accept=".pdf,apllication/pdf" onChange={handileFileChange} hidden id="resume-file" />

                <button className="btn-primary" onClick={() => fileInputRef.current.click()}>Choose PDF</button>

                <p className="upload-note">
                    PDF only · Maximum size: 5 MB
                </p>

                {error && (
                    <p className="upload-error" role="alert">
                        {error}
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

                        <button className="remove-button" onClick={removeFile} aria-label="Remove selected file">✕</button>
                    </div>
                )}
            </div>
        </section>
    )
}

export default ResumeUpload