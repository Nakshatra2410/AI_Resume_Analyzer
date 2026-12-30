import { useState } from "react";
import { loginUser, getCurrentUser, registerUser } from "../services/api";

function Auth({ onLogin }) {
    const [isLogin, setIsLogin] = useState(true)
    const [name, setName] = useState('')
    const [email, setEmail] = useState('')
    const [password, setPassword] = useState('')
    const [showPassword, setShowPassword] = useState(false)
    const [loading, setLoading] = useState(false)
    const [success, setSuccess] = useState('')
    const [error, setError] = useState('')

    async function handleSubmit(event) {
        event.preventDefault()
        if (loading) return
        setError('')
        setSuccess('')
        setLoading(true)

        try {
            //Registration
            if(!isLogin) {
                const result = await registerUser(name, email, password)

                setSuccess(result.message || 'Account created successfully! Please log in.')

                setIsLogin(true)
                setName('')
                setPassword('')

                return
            }

            //Login
            const result = await loginUser(email, password)

            const token = result.access_token

            if(!token) {
                throw new Error('Login response did not contain an access token.')
            }

            // Get authenticated user
            const User = await getCurrentUser(token)

            // Pass user and token to parent component
            onLogin(User, token)
        } catch(err) {
            setError(err.message || 'Something went wrong.')
        } finally {
            setLoading(false)
        }
    }

    return (
        <div className="auth-page">
            <div className="auth-card">
                <div className="auth-logo">R</div>
                <h2>{isLogin ? 'Welcome back!' : 'Create your account'}</h2>
                <p className="text-muted">
                    {isLogin
                    ? 'Log in to continue your career journey.'
                    : 'Start building your career with ResumeIQ.'}
                </p>
                <form onSubmit={handleSubmit}>
                    {!isLogin && (
                        <div className="form-group">
                            <label htmlFor="name">Full Name</label>
                            <input id="name" className="form-input" type="text" placeholder="Enter your name" value={name} onChange={(e) => setName(e.target.value)} required autoComplete="name" />
                        </div>
                    )}

                    <div className="form-group">
                        <label htmlFor="email">Email Address</label>
                        <input id="email" className="form-input" type="email" placeholder="you@example.com" value={email} onChange={(e) => setEmail(e.target.value)} required autoComplete="email" />
                    </div>

                    <div className="form-group">
                        <label htmlFor="password">Password</label>
                        <div className="password-wrapper">
                            <input id="password" className="form-input" type={showPassword ? 'text' : 'password'} placeholder="Enter your password" value={password} onChange={(e) => setPassword(e.target.value)} required autoComplete={isLogin ? "current-password" : "new-password"} />
                            <button type="button" className="password-toggle" onClick={() => setShowPassword(!showPassword)}>
                                {showPassword ? 'Hide' : 'Show'}
                            </button>
                        </div>
                    </div>

                    {error && (
                        <p className="auth-error" role="alert">
                            {error}
                        </p>
                    )}

                    {success && (
                        <p className="auth-success" role="status">
                            {success}
                        </p>
                    )}

                    <button type="submit" className="btn-primary auth-submit" disabled={loading}>
                        {loading ? 'Please wait...' : isLogin ? 'Log In' : 'Create Account'}
                    </button>

                </form>

                <p className="auth-switch">
                    {isLogin ? "Don't have an account?" : 'Already have an account?'}

                    <button 
                        type="button"
                        onClick={() => {
                            setIsLogin(!isLogin)
                            setError('')
                            setSuccess('')
                            setShowPassword(false)
                            setPassword('')
                        }}>
                        {isLogin ? 'Sign Up' : 'Log In'}
                    </button>
                </p>
            </div>
        </div>
    )
}

export default Auth