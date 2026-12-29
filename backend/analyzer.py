import re, os
from semantic_matcher import LocalSemanticMatcher

def normalize_section_heading(line: str) -> str:
    """
    Remove decorative characters from section headings.
    """
    line = line.casefold()

    line = re.sub(r"[^a-z0-9\s/&+-]", "", line)

    return line.strip(" :.-")

SEMANTIC_SIMILARITY_THRESHOLD = float(
    os.getenv("SEMANTIC_SIMILARITY_THRESHOLD", "0.60")
)

SEMANTIC_SKILL_CONTEXT = {
    # Backend Development
    "REST API": (
        "REST API development, designing HTTP endpoints "
        "and building backend web services"
    ),
    "Node.js": (
        "Server-side JavaScript development, building backend "
        "applications and handling asynchronous requests"
    ),
    "Express.js": (
        "Building web servers and backend APIs using "
        "Express middleware and HTTP request routing"
    ),
    "FastAPI": (
        "Building Python backend APIs using FastAPI routes, "
        "Pydantic request validation, dependency injection, "
        "and asynchronous endpoints."
    ),
    "Django": (
        "Developing Python web applications using Django, "
        "models, views, routing and ORM"
    ),
    "Flask": (
        "Building lightweight Python web applications "
        "and REST endpoints using Flask"
    ),
    "Spring Boot": (
        "Developing Java backend applications using "
        "Spring Boot, dependency injection and REST controllers"
    ),
    "GraphQL": (
        "Designing GraphQL APIs with schemas, queries, "
        "mutations and data resolvers"
    ),
    "Microservices": (
        "Designing distributed applications using independent "
        "services, service communication and API integration"
    ),

    # Frontend Development
    "React": (
        "Developing component-based web interfaces using "
        "React, reusable components, props and state"
    ),
    "Angular": (
        "Building frontend applications using Angular, "
        "components, services and data binding"
    ),
    "Vue.js": (
        "Developing reactive user interfaces using Vue "
        "components, directives and state management"
    ),
    "HTML": (
        "Structuring web pages using semantic HTML elements "
        "and accessible document markup"
    ),
    "CSS": (
        "Styling responsive web pages using CSS layouts, "
        "flexbox, grid and media queries"
    ),
    "Tailwind CSS": (
        "Building responsive interfaces using utility-first "
        "CSS classes and Tailwind styling"
    ),
    "Bootstrap": (
        "Creating responsive web interfaces using Bootstrap "
        "components and grid layouts"
    ),
    "Next.js": (
        "Developing React applications with server-side rendering, "
        "routing and full-stack web capabilities"
    ),

    # Databases
    "SQL": (
        "Writing database queries using joins, filtering, "
        "aggregation and relational data manipulation"
    ),
    "PostgreSQL": (
        "Using PostgreSQL relational database management system "
        "to create databases and tables, define schemas, execute "
        "SQL queries, manage transactions and connect applications "
        "to PostgreSQL databases."
    ),
    "MySQL": (
        "Managing relational databases, designing tables "
        "and querying structured data using MySQL"
    ),
    "MongoDB": (
        "Working with document-oriented databases, "
        "collections, BSON documents and aggregation pipelines"
    ),
    "Redis": (
        "Implementing in-memory data storage, caching "
        "and fast key-value data retrieval"
    ),
    "SQLite": (
        "Managing lightweight relational databases "
        "and executing SQL queries using SQLite"
    ),

    # DevOps and Cloud
    "Git": (
        "Managing source code versions using commits, branches, "
        "merges and collaborative version control"
    ),
    "GitHub": (
        "Hosting source code repositories and collaborating "
        "through pull requests, issues and Git workflows"
    ),
    "Docker": (
        "Building container images, writing Dockerfiles "
        "and deploying containerized applications"
    ),
    "Kubernetes": (
        "Orchestrating application containers using pods, "
        "deployments, services and cluster management"
    ),
    "AWS": (
        "Deploying and managing cloud applications using "
        "Amazon Web Services infrastructure"
    ),
    "Azure": (
        "Building and deploying cloud applications "
        "using Microsoft Azure services"
    ),
    "Linux": (
        "Managing Linux environments using shell commands, "
        "file permissions, processes and system administration"
    ),
    "CI/CD": (
        "Automating software build, testing and deployment "
        "pipelines through continuous integration and delivery"
    ),
    "Jenkins": (
        "Automating software builds, tests and deployments "
        "using Jenkins pipelines"
    ),
    "Terraform": (
        "Provisioning and managing cloud infrastructure "
        "using infrastructure-as-code configurations"
    ),

    # AI and Machine Learning
    "Machine Learning": (
        "Training predictive machine learning models "
        "using datasets, feature engineering and evaluation"
    ),
    "Deep Learning": (
        "Building and training neural networks "
        "for complex pattern recognition tasks"
    ),
    "NLP": (
        "Processing and analyzing human language using "
        "text classification, tokenization and language models"
    ),
    "Computer Vision": (
        "Analyzing images and videos using image processing, "
        "visual feature extraction and recognition models"
    ),
    "Generative AI": (
        "Building AI applications that generate text, "
        "images or other content using generative models"
    ),
    "Large Language Models": (
        "Developing applications using large language models, "
        "prompt engineering and language model inference"
    ),
    "TensorFlow": (
        "Building and training machine learning and "
        "deep learning models using TensorFlow"
    ),
    "PyTorch": (
        "Developing and training neural networks "
        "using PyTorch tensors and deep learning modules"
    ),
    "Pandas": (
        "Cleaning, transforming and analyzing structured "
        "datasets using Pandas DataFrames"
    ),
    "NumPy": (
        "Performing numerical computing and array-based "
        "mathematical operations using NumPy"
    ),
    "Scikit-learn": (
        "Building machine learning pipelines, preprocessing "
        "datasets and evaluating models using Scikit-learn"
    ),
    "OpenCV": (
        "Processing images and videos using computer vision "
        "operations, image transformations and feature detection"
    ),
        # Programming Languages
    "Java": (
        "Developing object-oriented applications using Java, "
        "classes, inheritance, collections and exception handling"
    ),
    "Python": (
        "Writing Python scripts and applications using Python syntax, "
        "functions, modules, libraries, and data structures."
    ),
    "C": (
        "Developing programs using C, pointers, memory management "
        "and structured programming"
    ),
    "C++": (
        "Developing applications using C++, object-oriented "
        "programming, STL and memory management"
    ),
    "C#": (
        "Building applications using C sharp, .NET, "
        "object-oriented programming and application frameworks"
    ),
    "JavaScript": (
        "Developing interactive web applications using "
        "JavaScript, DOM manipulation and asynchronous programming"
    ),
    "TypeScript": (
        "Developing type-safe JavaScript applications using "
        "static typing, interfaces and TypeScript features"
    ),
    "PHP": (
        "Building dynamic server-side web applications "
        "and backend functionality using PHP"
    ),
    "Go": (
        "Developing concurrent backend services using Go, "
        "goroutines, channels and Go programming"
    ),
    "Ruby": (
        "Developing applications using Ruby, object-oriented "
        "programming and Ruby application frameworks"
    ),
    "Kotlin": (
        "Developing applications using Kotlin, "
        "object-oriented programming and Kotlin language features"
    ),
    "Swift": (
        "Developing iOS applications using Swift, "
        "Apple frameworks and mobile application programming"
    ),

    # Cloud
    "Google Cloud": (
        "Deploying and managing cloud applications using "
        "Google Cloud Platform infrastructure and services"
    ),

    # Databases
    "Oracle Database": (
        "Managing enterprise relational databases, "
        "writing SQL queries and administering Oracle Database"
    ),

    # DevOps
    "GitLab": (
        "Managing source code and automating software "
        "development workflows using GitLab repositories and CI/CD"
    ),
}


def has_skill_specific_evidence(skill: str, evidence: str) -> bool:
    """
    Reject evidence that is too generic to support
    a specific technology skill.
    """
    evidence_lower = evidence.lower()

    generic_evidence = {
        "AWS": [
            "cloud platforms",
            "deployment ready",
            "easy deployment",
        ],
        "FastAPI": [
            "node.js",
            "express",
        ],
        "Django": [
            "node.js",
            "express",
        ],
        "Flask": [
            "node.js",
            "express",
        ],
        "Spring Boot": [
            "node.js",
            "express",
        ],
        "MySQL": [
            "database management systems",
            "database management",
        ],
        "PostgreSQL": [
            "database management systems",
            "database management",
        ],
    }

    rejected_phrases = generic_evidence.get(skill, [])

    return not any(
        phrase in evidence_lower
        for phrase in rejected_phrases
    )

semantic_matcher = LocalSemanticMatcher()

# Canonical skill names and their commonly used variations

SKILL_ALIASES = {
    # Programming Languages
    "Java": ["java"],
    "Python": ["python"],
    "C": ["c language"],
    "C++": ["c++", "cpp"],
    "C#": ["c#", "c sharp"],
    "JavaScript": ["javascript"],
    "TypeScript": ["typescript", "ts"],
    "PHP": ["php"],
    "Go": ["golang"],
    "Ruby": ["ruby"],
    "Kotlin": ["kotlin"],
    "Swift": ["swift"],

    # Frontend Development
    "React": ["react", "react.js", "reactjs", "react js"],
    "Angular": ["angular", "angularjs"],
    "Vue.js": ["vue", "vue.js", "vuejs"],
    "HTML": ["html", "html5"],
    "CSS": ["css", "css3"],
    "Tailwind CSS": ["tailwind", "tailwind css"],
    "Bootstrap": ["bootstrap"],
    "Next.js": ["next.js", "nextjs"],

    # Backend Development
    "Node.js": ["node.js", "nodejs", "node js"],
    "Express.js": ["express", "express.js", "expressjs"],
    "FastAPI": ["fastapi", "fast api"],
    "Django": ["django"],
    "Flask": ["flask"],
    "Spring Boot": ["spring boot", "springboot"],
    "REST API": [
        "rest api",
        "rest apis",
        "restful api",
        "restful apis",
        "restful services"
    ],
    "GraphQL": ["graphql"],
    "Microservices": ["microservices", "micro services"],

    # Databases
    "SQL": ["sql", "structured query language"],
    "PostgreSQL": ["postgresql", "postgres", "postgres db"],
    "MySQL": ["mysql"],
    "MongoDB": ["mongodb", "mongo db"],
    "Redis": ["redis"],
    "SQLite": ["sqlite"],
    "Oracle Database": ["oracle database", "oracle db"],

    # DevOps and Cloud
    "Git": ["git", "version control with git"],
    "GitHub": ["github"],
    "GitLab": ["gitlab"],
    "Docker": ["docker", "containerization with docker"],
    "Kubernetes": ["kubernetes", "k8s"],
    "AWS": ["aws", "amazon web services"],
    "Azure": ["azure", "microsoft azure"],
    "Google Cloud": ["google cloud", "gcp"],
    "Linux": ["linux"],
    "CI/CD": ["ci/cd", "continuous integration", "continuous deployment"],
    "Jenkins": ["jenkins"],
    "Terraform": ["terraform"],

    # AI and Machine Learning
    "Machine Learning": ["machine learning", "ml"],
    "Deep Learning": ["deep learning", "dl"],
    "NLP": ["natural language processing", "nlp"],
    "Computer Vision": ["computer vision"],
    "Generative AI": ["generative ai", "gen ai"],
    "Large Language Models": ["large language models", "llm", "llms"],
    "TensorFlow": ["tensorflow"],
    "PyTorch": ["pytorch"],
    "Pandas": ["pandas"],
    "NumPy": ["numpy"],
    "Scikit-learn": ["scikit-learn", "sklearn"],
    "OpenCV": ["opencv"],
}

def extract_skills(text: str) -> list[str]:
    """
    Extract recognized skills from resume or jd.
    Returns canonical skill names without duplicates.
    """

    if not text:
        return []

    found_skills = []

    normalized_text = text.casefold()

    for skill, aliases in SKILL_ALIASES.items():
        for alias in aliases:
            pattern = (
                r"(?<![a-z0-9])"
                + re.escape(alias.casefold())
                + r"(?![a-z0-9])"
            )

            if re.search(pattern, normalized_text):
                found_skills.append(skill)
                break

    return found_skills


def find_semantic_skill_evidence(
    resume_text: str,
    missing_skills: list[str]
) -> list[dict]:
    """
    Find resume sentences that are semantically related
    to missing job skills.

    Semantic evidence is informational only. It does not
    automatically mark a skill as possessed.
    """
    if not resume_text or not missing_skills:
        return []

    import re

    raw_lines = [
        line.strip()
        for line in resume_text.splitlines()
        if line.strip()
    ]

    resume_sentences = []

    for line in raw_lines:
        parts = [
            sentence.strip()
            for sentence in re.split(r"(?<=[.!?])\s+", line)
            if len(sentence.strip()) >= 15
        ]

        resume_sentences.extend(parts)

    for index in range(len(raw_lines)):
        for window_size in (2, 3):
            end_index = index + window_size

            if end_index <= len(raw_lines):
                combined = " ".join(
                    raw_lines[index:end_index]
                ).strip()

                if len(combined) >= 15:
                    resume_sentences.append(combined)

    resume_sentences = [
        sentence
        for sentence in resume_sentences
        if len(sentence) >= 15
    ]

    if not resume_sentences:
        return []

    generic_phrases = {
        "technical skills",
        "database management systems",
        "programming languages",
        "frontend development",
        "backend development",
        "tools",
        "technical summary",
        "achievements",
        "key strengths",
        "education",
        "projects",
    }

    resume_sentences = [
        sentence
        for sentence in resume_sentences
        if sentence.lower().strip(" :.-") not in generic_phrases
    ]

    results = []

    for skill in missing_skills:
        skill_context = SEMANTIC_SKILL_CONTEXT.get(
            skill,
            skill
        )

        eligible_sentences = [
            sentence
            for sentence in resume_sentences
            if has_skill_specific_evidence(skill, sentence)
        ]

        if not eligible_sentences:
            continue

        similarities = semantic_matcher.calculate_similarities(
            skill_context,
            eligible_sentences
        )

        if not similarities:
            continue

        best_index = max(
            range(len(similarities)),
            key=lambda index: similarities[index]
        )

        best_score = similarities[best_index]

        best_evidence = eligible_sentences[best_index]

        if best_score >= SEMANTIC_SIMILARITY_THRESHOLD:
            results.append({
                "required_skill": skill,
                "evidence": best_evidence,
                "similarity": best_score
            })

    return results

def compare_skills(resume_text: str, job_description: str) -> dict:
    """
    Compare resume skills with job description skills.
    """
    resume_skills = set(extract_skills(resume_text))
    required_skills = set(extract_skills(job_description))

    matched_skills = sorted(resume_skills & required_skills)
    missing_skills = sorted(required_skills - resume_skills)

    semantic_evidence = find_semantic_skill_evidence(
        resume_text,
        sorted(missing_skills)
    )

    total_required = len(required_skills)

    if total_required == 0:
        skill_match_score = 0.0
    else:
        skill_match_score = round(
            len(matched_skills) / total_required * 100, 2
        )

    return {
        "resume_skills": sorted(resume_skills),
        "required_skills": sorted(required_skills),
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "semantic_evidence": semantic_evidence,
        "skill_match_score": skill_match_score
    }



def calculate_experience_score(resume_text: str) -> float:
    if not resume_text:
        return 0.0

    text = resume_text.casefold()

    experience_headers = [
        "work experience",
        "professional experience",
        "employment history",
        "internship experience",
        "experience"
    ]

    other_headers = [
        "education",
        "academic projects",
        "personal projects",
        "projects",
        "technical skills",
        "skills",
        "certifications",
        "achievements",
        "summary",
        "objective",
        "interests"
    ]

    lines = text.splitlines()
    experience_start = -1
    is_internship_section = False

    for index, line in enumerate(lines):
        heading = line.strip().rstrip(":")

        if heading in experience_headers:
            experience_start = index + 1
            is_internship_section = heading == "internship experience"
            break

    if experience_start == -1:
        return 0.0

    experience_lines = []

    for line in lines[experience_start:]:
        heading = line.strip().rstrip(":")

        if heading in other_headers:
            break

        experience_lines.append(line)

    experience_text = "\n".join(experience_lines)

    if not experience_text.strip():
        return 0.0

    opportunity_phrases = [
        "looking for an internship",
        "seeking an internship",
        "looking for work experience",
        "seeking work experience",
        "interested in internship opportunities",
        "seeking job opportunities"
    ]

    if any(phrase in experience_text for phrase in opportunity_phrases):
        return 0.0

    experience_indicators = [
        "internship",
        "intern",
        "worked as",
        "employed as",
        "software developer",
        "software engineer",
        "developer",
        "engineer"
    ]

    has_experience = any(
        indicator in experience_text
        for indicator in experience_indicators
    )

    if not has_experience:
        return 0.0

    duration_patterns = [
        r"\b\d+\s+years?\b",
        r"\b\d+\s+months?\b",
        r"\b(?:jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\s+\d{4}\s*[-–to]+\s*(?:jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\s+\d{4}\b",
        r"\b20\d{2}\s*[-–to]+\s*20\d{2}\b"
    ]

    has_duration = any(
        re.search(pattern, experience_text)
        for pattern in duration_patterns
    )

    is_internship = (
        is_internship_section
        or "internship" in experience_text
        or "intern" in experience_text
    )

    if is_internship:
        return 15.0 if has_duration else 10.0

    return 20.0 if has_duration else 10.0

def calculate_project_score(
        resume_text: str,
        required_skills: list[str]
) -> float:

    if not resume_text or not required_skills:
        return 0.0

    text = resume_text.casefold()

    project_headers = [
        "projects",
        "academic projects",
        "personal projects",
        "key projects",
        "project experience",
        "projects undertaken",
        "relevant projects"
    ]

    other_section_headers = [
        "education",
        "experience",
        "work experience",
        "professional experience",
        "skills",
        "technical skills",
        "certifications",
        "achievements",
        "summary",
        "objective",
        "internships"
    ]

    lines = text.splitlines()

    project_start = -1
    project_end = len(lines)

    for index, line in enumerate(lines):
        normalized_heading = normalize_section_heading(line)

        if normalized_heading in project_headers:
            project_start = index + 1
            break

    if project_start == -1:
        return 0.0

    for index in range(project_start, len(lines)):
        normalized_heading = normalize_section_heading(lines[index])

        if normalized_heading in other_section_headers:
            project_end = index
            break

    project_text = "\n".join(
        lines[project_start:project_end]
    ).strip()

    if not project_text:
        return 0.0

    project_skills = set(extract_skills(project_text))
    required_skills_set = set(required_skills)

    matched_project_skills = (
        project_skills & required_skills_set
    )

    if len(matched_project_skills) >= 3:
        return 15.0

    elif len(matched_project_skills) == 2:
        return 12.0

    elif len(matched_project_skills) == 1:
        return 8.0

    return 0.0


def calculate_education_score(
    resume_text: str,
    job_description: str = ""
) -> float:
    if not resume_text:
        return 0.0

    text = resume_text.casefold()

    education_headers = [
        "education",
        "educational qualifications",
        "academic qualifications",
        "academic background"
    ]

    other_headers = [
        "experience",
        "work experience",
        "professional experience",
        "internship experience",
        "projects",
        "academic projects",
        "personal projects",
        "technical skills",
        "skills",
        "certifications",
        "achievements",
        "summary",
        "objective"
    ]

    lines = text.splitlines()
    education_start = -1

    for index, line in enumerate(lines):
        normalized_heading = normalize_section_heading(line)

        if normalized_heading in education_headers:
            education_start = index + 1
            break

    if education_start == -1:
        return 0.0

    education_lines = []

    for line in lines[education_start:]:
        normalized_heading = normalize_section_heading(line)

        if normalized_heading in other_headers:
            break

        education_lines.append(line)

    education_text = "\n".join(education_lines)

    if not education_text.strip():
        return 0.0

    masters_degrees = [
        "master of science",
        "master of technology",
        "master of engineering",
        "master of computer applications",
        "m.tech", "mtech", "m.sc", "msc", "mca", "mba"
    ]

    bachelors_degrees = [
        "bachelor of",
        "b.tech", "btech", "b.e.", "b.sc", "bsc",
        "bca", "b.com", "bcom", "bachelor's degree"
    ]

    diplomas = [
        "diploma in",
        "associate degree"
    ]

    relevant_fields = [
        "computer science",
        "information technology",
        "software engineering",
        "computer engineering",
        "information systems"
    ]

    has_relevant_field = any(
        field in education_text for field in relevant_fields
    )

    has_relevant_job_field = any(
        field in job_description.casefold()
        for field in relevant_fields
    )

    if any(degree in education_text for degree in masters_degrees):
        return 10.0 if has_relevant_field or not has_relevant_job_field else 8.0

    if any(degree in education_text for degree in bachelors_degrees):
        return 10.0 if has_relevant_field or not has_relevant_job_field else 7.0

    if any(diploma in education_text for diploma in diplomas):
        return 5.0

    return 0.0

def normalize_keyword(word: str) -> str:

    word = word.casefold()

    # Handle common word endings
    if len(word) > 5 and word.endswith("ing"):
        word = word[:-3]

    elif len(word) > 4 and word.endswith("ed"):
        word = word[:-2]

    elif len(word) > 4 and word.endswith("es"):
        word = word[:-2]

    elif len(word) > 3 and word.endswith("s"):
        word = word[:-1]

    return word


def calculate_keyword_score(
    resume_text: str,
    job_description: str
) -> float:

    if not resume_text or not job_description:
        return 0.0

    stop_words = {
        "the", "and", "for", "with", "you", "your",
        "are", "our", "this", "that", "will", "have",
        "has", "from", "into", "who", "what", "their",
        "they", "can", "should", "must", "ability",
        "work", "working", "looking", "experience",
        "years", "year", "using", "use", "good",
        "a", "an", "to", "of", "in", "on", "is",
        "as", "by", "or", "at", "be", "we", "it"
    }

    technical_phrases = [
        "machine learning",
        "deep learning",
        "artificial intelligence",
        "data structures",
        "object oriented programming",
        "rest api",
        "rest apis",
        "version control",
        "cloud computing",
        "web development",
        "database management",
        "software development",
        "problem solving"
    ]

    def extract_keywords(text: str) -> set[str]:
        text = text.casefold()
        keywords = set()

        for phrase in technical_phrases:
            pattern = (
                r"(?<![a-z0-9])"
                + re.escape(phrase)
                + r"(?![a-z0-9])"
            )

            if re.search(pattern, text):
                keywords.add(normalize_keyword(phrase))

                text = re.sub(pattern, " ", text)

        words = re.findall(r"\b[a-zA-Z]{2,}\b", text)

        for word in words:
            normalized = normalize_keyword(word)

            if word not in stop_words and len(normalized) >= 2:
                keywords.add(normalized)

        return keywords

    cleaned_description = job_description.casefold()

    # Remove recognized technical skills to avoid
    # double-counting them in the keyword score.
    for skill, aliases in SKILL_ALIASES.items():
        for alias in [skill] + aliases:
            pattern = (
                r"(?<![a-z0-9])"
                + re.escape(alias.casefold())
                + r"(?![a-z0-9])"
            )

            cleaned_description = re.sub(
                pattern, " ", cleaned_description
            )

    job_keywords = extract_keywords(cleaned_description)
    resume_keywords = extract_keywords(resume_text)

    if not job_keywords:
        return 0.0

    matched_keywords = job_keywords & resume_keywords

    score = (
        len(matched_keywords) / len(job_keywords)
    ) * 15

    return round(score, 2)

def calculate_ats_score(
        resume_text: str,
        job_description: str
) -> dict:

    if not resume_text or not job_description:
        return {
            "ats_score": 0.0,
            "score_breakdown": {
            "skills_score": 0.0,
            "experience_score": 0.0,
            "project_score": 0.0,
            "education_score": 0.0,
            "keyword_score": 0.0
        },
        "matched_skills": [],
        "missing_skills": [],
        "resume_skills": [],
        "required_skills": [],
        "semantic_evidence": []
    }

    # 1. Skills score (max 40)
    skill_result = compare_skills(
        resume_text,
        job_description
    )

    skills_score = round(
        skill_result["skill_match_score"] * 0.40,
        2
    )

    # 2. Experience score (max 20)
    experience_score = calculate_experience_score(
        resume_text
    )

    # 3. Project score (max 15)
    project_score = calculate_project_score(
        resume_text,
        skill_result["required_skills"]
    )

    # 4. Education score (max 10)
    education_score = calculate_education_score(
        resume_text,
        job_description
    )

    # 5. Keyword score (max 15)
    keyword_score = calculate_keyword_score(
        resume_text,
        job_description
    )

    total_score = round(
        skills_score
        + experience_score
        + project_score
        + education_score
        + keyword_score,
        2
    )

    return {
        "ats_score": total_score,
        "score_breakdown": {
          "skills_score": skills_score,
            "experience_score": experience_score,
            "project_score": project_score,
            "education_score": education_score,
            "keyword_score": keyword_score
        },
        "matched_skills": skill_result["matched_skills"],
        "missing_skills": skill_result["missing_skills"],
        "resume_skills": skill_result["resume_skills"],
        "required_skills": skill_result["required_skills"],
        "semantic_evidence": skill_result["semantic_evidence"]
    }

def generate_suggestions(
        ats_result: dict
) -> list[str]:

    suggestions = []

    missing_skills = ats_result["missing_skills"]
    score_breakdown = ats_result["score_breakdown"]

    # 1. Missing technical skills
    if missing_skills:
        skills = ", ".join(missing_skills)

        suggestions.append(
            f"Consider learning and demonstrating these "
            f"job-required skills: {skills}"
        ) 

    # 2. Experience improvement
    if score_breakdown["experience_score"] < 20:
        suggestions.append(
            "Strengthen your experience section by including "
            "relevant internships, work experience, responsibilities, "
            "and employment durations, if applicable."
        )

    # 3. Project improvement
    if score_breakdown["project_score"] < 15:
        suggestions.append(
            "Add relevant projects that demonstrate the technical "
            "skills required for this role. Describe your contribution "
            "and the technologies used."
        )

    # 4. Education improvement
    if score_breakdown["education_score"] < 10:
        suggestions.append(
            "Clearly mention your educational qualification, "
            "degree, specialization, and institution."
        )

    # 5. Keyword improvement
    if score_breakdown["keyword_score"] < 10:
        suggestions.append(
            "Include relevant technical and role-specific keywords "
            "from the job description naturally in your resume, "
            "where they accurately reflect your experience."
        )

    return suggestions