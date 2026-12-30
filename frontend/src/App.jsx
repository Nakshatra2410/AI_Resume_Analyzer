import { useEffect, useRef, useState } from "react";
import './App.css'
import Auth from "./components/Auth";
import { getCurrentUser } from "./services/api";
import ResumeUpload from "./components/ResumeUpload";
import ResumeHistory from "./components/ResumeHistory";
import AnalysisForm from "./components/AnalysisForm";
import AnalysisResult from "./components/AnalysisResult";
import AnalysisHistory from "./components/AnalysisHistory";

function App() {
    const [user, setUser] = useState(null)
    const [checkingSession, setCheckingSession] = useState(true)
    const [refreshTrigger, setRefreshTrigger] = useState(0)
    const [analysisResult, setAnalysisResult] = useState(null)
    const analysisResultRef = useRef(null)
    const [analysisRefreshTrigger, setAnalysisRefreshTrigger] = useState(0)

    //Restore existing login session
    useEffect(() => {
        async function restoreSession() {
            const token = sessionStorage.getItem('access_token')

            if(!token) {
                setCheckingSession(false)
                return
            }

            try {
                const userData = await getCurrentUser(token)
                setUser(userData)
            } catch(error) {
                sessionStorage.removeItem('access_token')
                setUser(null)
            } finally {
                setCheckingSession(false)
            }
        }

        restoreSession()
    }, [])

    //Handle successful login
    function handleLogin(userData, token) {
        sessionStorage.setItem('access_token', token)
        setUser(userData)
    }

    //Handle logout
    function handleLogout() {
        sessionStorage.removeItem('access_token')
        setUser(null)
    }

    function handleUploadSuccess() {
        setRefreshTrigger((previous) => previous + 1)
    }

    function handleResumeDeleteSuccess() {
        setRefreshTrigger((previous) => previous + 1)
        setAnalysisRefreshTrigger((previous) => previous + 1)
        setAnalysisResult(null)
    }

    function handleAnalysisComplete(result) {
        setAnalysisResult(result)
        setAnalysisRefreshTrigger((previous) => previous + 1)
    }

    useEffect(() => {
        if (analysisResult) {
            analysisResultRef.current?.scrollIntoView({
                behavior: "smooth",
                block: "start",
            });
        }
    }, [analysisResult]);

    //Show loading screen while checking session
    if(checkingSession) {
        return (
            <div className="app-container">
                <div className="session-loading">
                    <div className="loading-spinner"></div>
                    <p>Restoring your session...</p>
                </div>
            </div>
        )
    }

    //Show login page
    if(!user) {
        return <Auth onLogin={handleLogin} />
    }

    const token = sessionStorage.getItem('access_token')

    //Show authenticated page
    return (
        <div className="app-container">
            <nav className="navbar">
                <div className="brand">
                    <span className="brand-icon">R</span>
                    <span>ResumeIQ</span>
                </div>

                <button 
                    className="btn-secondary" 
                    onClick={handleLogout}>
                    Log Out
                </button>
            </nav>

            <main>
                <section className="hero-section">
                    <div className="hero-badge">✦ You're logged in</div>
                    <h1>
                        Welcome, <span>{user.name}!</span>
                    </h1>
                    <p className="hero-description">
                        Your career journey starts here.
                        Let's make your resume stand out.
                    </p>
                </section>

                <ResumeUpload token={token} onUploadSuccess={handleUploadSuccess} />

                <ResumeHistory token={token} refreshTrigger={refreshTrigger} onDeleteSuccess={handleResumeDeleteSuccess} />

                <AnalysisForm
                    token={token}
                    refreshTrigger={refreshTrigger}
                    onAnalysisComplete={handleAnalysisComplete}
                />

                <AnalysisHistory
                    token={token}
                    refreshTrigger={analysisRefreshTrigger}
                    onViewAnalysis={setAnalysisResult}
                />

                <div ref={analysisResultRef}>
                    <AnalysisResult result={analysisResult} />
                </div>
            </main>
        </div>
    )
}

export default App