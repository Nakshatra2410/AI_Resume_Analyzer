import './App.css'
import ResumeUpload from './components/ResumeUpload'

function App() {

  return (
    <div className="app-container">

      {/* Navigation */}
      <nav className='navbar'>
        <div className='brand'>
          <span className='brand-icon'>R</span>
          <span>ResumeIQ</span>
        </div>

        <span className='nav-tag'>AI Resume Analyzer</span>
      </nav>

      {/* Hero Section */}
      <main className='hero-section'>
        <div className='hero-badge'>
          ✦ Smart Resume Analysis
        </div>

        <h1>
          Your career, 
          <span> upgraded.</span>
        </h1>

        <p className='hero-description'>
          Turn your resume into your next oppurtunity.
          Analyze your ATS score, discover skill gaps,
          and get actionable suggestions to stand out.
        </p>

        <a href='#features' className='btn-primary'>
          Explore Features →
        </a>

        <p className='hero-note'>
          Your career journey starts with one resume.
        </p>
      </main>

      {/* Features */}
      <section className='features-section' id='features'>
        <h2>Everything you need to get noticed.</h2>

        <div className='features-grid'>
          <div className='card feature-card'>
            <div className='feature-icon'>📊</div>
            <h3>ATS Score</h3>
            <p className='text-muted'>
              Understand how well your resume matches
              common applicant tracking criteria.
            </p>
          </div>

          <div className='card feature-card'>
            <div className="feature-icon">🎯</div>
            <h3>Skill Gap Analysis</h3>
            <p className='text-muted'>
              Identify missing skills and discover
              areas where your resume can improve.
            </p>
          </div>

          <div className='card feature-card'>
            <div className="feature-icon">✨</div>
            <h3>Improvement Tips</h3>
            <p className='text-muted'>
              Get practical suggestions to make
              your resume clearer and stronger.
            </p>  
          </div>
        </div>
      </section>

      <ResumeUpload />

    </div>
  )
}

export default App