# AI Resume Analyzer

An intelligent resume analysis platform that evaluates how well a candidate's resume matches a given job description. It identifies relevant skills, highlights missing skills, provides actionable improvement suggestions, and calculates an ATS-style compatibility score.

## Features

- **User Authentication:** Secure registration and login using JWT authentication and Argon2 password hashing.
- **Resume Upload:** Upload PDF resumes with file-type and size validation (maximum 5 MB).
- **ATS Score Analysis:** Evaluate resume compatibility using a weighted scoring system.
- **Skill Matching:** Identify matched and missing skills using keyword and alias-based matching.
- **Semantic Skill Evidence:** Identify potentially relevant experience and technical evidence using Sentence Transformers.
- **Improvement Suggestions:** Generate rule-based recommendations to improve resume alignment with job descriptions.
- **Resume History:** View previously uploaded resumes.
- **Analysis History:** Access previously completed resume analyses.
- **Duplicate Analysis Prevention:** Prevent repeated analysis of the same resume against the same job description.
- **Analysis Comparison:** Compare two analyses, including ATS scores and matched and missing skills.
- **Resume Deletion:** Delete uploaded resumes and their associated analyses.

## Technology Stack

| Component | Technologies |
|---|---|
| Frontend | React 19, Vite 8 |
| Backend | Python, FastAPI |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Authentication | JWT, Argon2 |
| PDF Processing | PyMuPDF |
| Semantic Matching | Sentence Transformers, all-MiniLM-L6-v2 |
| Testing | Pytest, HTTPX |
| Styling | CSS |

## ATS Scoring System

The analyzer calculates an ATS-style compatibility score using the following weighted categories:

| Category | Weight |
|---|---:|
| Skills | 40% |
| Experience | 20% |
| Projects | 15% |
| Education | 10% |
| Keywords | 15% |
| **Total** | **100%** |

The score represents estimated resume alignment with the supplied job description. It is not an actual score from a commercial Applicant Tracking System.

### Semantic Skill Evidence

The application uses the `all-MiniLM-L6-v2` sentence-transformer model to identify potentially relevant resume evidence for skills that were not detected through exact keyword matching.

Semantic evidence is presented separately as supporting information. It does not automatically convert a missing skill into a confirmed matched skill.

## Project Structure

```text
AI_Resume_Analyzer/
│
├── backend/
│   ├── tests/
│   ├── uploads/
│   ├── main.py
│   ├── analyzer.py
│   ├── semantic_matcher.py
│   ├── ai_service.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── security.py
│   ├── dependencies.py
│   ├── requirements.txt
│   └── .env
│
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── components/
│   │   ├── services/
│   │   └── ...
│   ├── package.json
│   └── .env
│
└── README.md
```

## Installation and Setup

### Prerequisites

Install the following:

- Python 3.11 or later
- Node.js and npm
- PostgreSQL
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/Nakshatra2410/AI_Resume_Analyzer.git
cd AI_Resume_Analyzer
```

### 2. Set Up the PostgreSQL Database

Create a PostgreSQL database:

```sql
CREATE DATABASE resume_analyzer_db;
```

Make sure your PostgreSQL server is running.

### 3. Configure the Backend

Create and activate a virtual environment from the project root:

**Windows PowerShell:**

```powershell
cd backend
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

Create a `.env` file inside the `backend` directory:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=resume_analyzer_db
DB_USER=your_postgres_username
DB_PASSWORD=your_postgres_password

JWT_SECRET_KEY=your_secure_random_secret
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

OPENAI_API_KEY=
OPENAI_MODEL=
```

Replace the database credentials and JWT secret with your own values.

The OpenAI environment variables are currently reserved configuration settings; AI inference is disabled in the current implementation.

### 4. Start the Backend

From the `backend` directory, with the virtual environment activated:

```powershell
uvicorn main:app --reload
```

Backend:

```text
http://127.0.0.1:8000
```

Interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

### 5. Configure the Frontend

Open another terminal and navigate to the frontend directory:

```powershell
cd frontend
npm install
```

Create a `.env` file inside `frontend`:

```env
VITE_API_BASE_URL=http://127.0.0.1:8000
```

### 6. Start the Frontend

```powershell
npm run dev
```

Open the local URL displayed by Vite, usually:

```text
http://localhost:5173
```

## API Endpoints

### Authentication

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/v1/users/register` | Register a user |
| POST | `/api/v1/users/login` | Authenticate a user |
| GET | `/api/v1/users/me` | Retrieve the authenticated user's profile |

### Resume Management

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/v1/resumes` | Upload a resume |
| GET | `/api/v1/resumes` | Retrieve uploaded resumes |
| DELETE | `/api/v1/resumes/{resume_id}` | Delete a resume |

### Resume Analysis

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/v1/analyses` | Analyze a resume against a job description |
| GET | `/api/v1/analyses` | Retrieve analysis history |
| GET | `/api/v1/analyses/{analysis_id}` | Retrieve a specific analysis |

Additional endpoints:

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Backend welcome message |
| GET | `/health` | Backend health check |

## Running Tests

The backend uses Pytest for automated testing.

From the project root, activate the backend virtual environment and run:

```powershell
$env:PYTHONPATH = (Resolve-Path backend).Path
pytest backend/tests -v
```

**Latest test result: 94 passed.**

## Production Build

To generate the frontend production build:

```powershell
cd frontend
npm run build
```

The production files are generated in the `frontend/dist` directory.

## Security Considerations

- Passwords are hashed using Argon2.
- Authentication is implemented using JWT access tokens.
- Resume uploads are restricted to PDF files.
- Uploaded file size is limited to 5 MB.
- User-specific authorization is applied to resume and analysis operations.
- Environment variables are used for sensitive configuration.
- Uploaded resumes and environment files should never be committed to the repository.

## Current Limitations

- AI-generated suggestions are currently disabled; the application uses rule-based suggestions.
- ATS scores are estimates based on the application's scoring logic and are not guaranteed to match commercial ATS results.
- Semantic evidence indicates potentially relevant content and should be reviewed by the user.

## Future Improvements

- Enable AI-powered resume improvement recommendations.
- Expand semantic skill matching and evaluation.
- Improve resume parsing and experience analysis.
- Add further evaluation of scoring accuracy.

## Author

**Nakshatra**

GitHub: [Nakshatra2410](https://github.com/Nakshatra2410)

---

*Built as a full-stack AI-assisted resume analysis project.*