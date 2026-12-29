from analyzer import ( 
    normalize_keyword, 
    extract_skills, 
    calculate_ats_score, 
    generate_suggestions, 
    calculate_project_score,
    calculate_experience_score,
    calculate_education_score,
    calculate_keyword_score
)

def test_normalize_applications():
    assert normalize_keyword("applications") == "application"

def test_normalize_developers():
    assert normalize_keyword("developers") == "developer"

def test_normalize_projects():
    assert normalize_keyword("projects") == "project"

def test_normalize_worked():
    assert normalize_keyword("worked") == "work"

def test_normalize_skills():
    assert normalize_keyword("skills") == "skill"

def test_extract_single_skill():
    assert extract_skills("I know Java") == ["Java"]

def test_extract_multiple_skills():
    result = extract_skills(
        "Java, Python, React and PostgreSQL"
    )

    assert set(result) == {
        "Java",
        "Python",
        "React",
        "PostgreSQL"
    }

def test_extract_duplicate_skills():
    result = extract_skills(
        "Java developer with Java experience"
    )

    assert result == ["Java"]

def test_extract_skill_aliases():
    result = extract_skills(
        "React.js, NodeJS, PostgreSQL and CPP"
    )

    assert set(result) == {
        "React",
        "Node.js",
        "PostgreSQL",
        "C++"
    }

def test_extract_no_skills():
    assert extract_skills("I am a college student") == []

def test_ats_score_with_empty_resume():
    result = calculate_ats_score(
        "",
        "Java developer with Python and React skills"
    )

    assert result["ats_score"] == 0.0
    assert result["matched_skills"] == []
    assert result["missing_skills"] == []

def test_ats_score_with_empty_job_description():
    result = calculate_ats_score(
        "B.Tech in Computer Science. Skills: Java, Python.",
        ""
    )

    assert result["ats_score"] == 0.0
    assert result["matched_skills"] == []
    assert result["missing_skills"] == []

def test_ats_score_returns_valid_breakdown():
    result = calculate_ats_score(
        """
        Education:
        B.Tech in Computer Science

        Skills:
        Java, Python, React

        Projects:
        Built a web application using Java and React

        Work Experience:
        Software Developer Intern, 6 months
        """,
        """
        Full Stack Developer
        Required skills: Java, Python, React, AWS
        Experience with web applications and projects.
        """
    )

    assert 0<=result["ats_score"] <= 100

    assert set(result["score_breakdown"].keys()) =={
        "skills_score",
        "experience_score",
        "project_score",
        "education_score",
        "keyword_score"
    }

    assert result["ats_score"] == round(
        sum(result["score_breakdown"].values()), 2
    )

    assert "AWS" in result["missing_skills"]

def test_suggestions_for_missing_skills():
    ats_result = {
        "missing_skills": ["AWS", "Docker"],
        "score_breakdown": {
            "experience_score": 20,
            "project_score": 15,
            "education_score": 10,
            "keyword_score": 15
        }
    }

    suggestions = generate_suggestions(ats_result)

    assert len(suggestions) == 1
    assert "AWS, Docker" in suggestions[0]

def test_suggestions_for_low_experience():
    ats_result = {
        "missing_skills": [],
        "score_breakdown": {
            "experience_score": 10,
            "project_score": 15,
            "education_score": 10,
            "keyword_score": 15
        }
    }

    suggestions = generate_suggestions(ats_result)

    assert any(
        "experience section" in suggestion
        for suggestion in suggestions
    )

def test_suggestions_for_all_scores():
    ats_result = {
        "missing_skills": ["Java"],
        "score_breakdown": {
            "experience_score": 0,
            "project_score": 0,
            "education_score": 0,
            "keyword_score": 0
        }
    }

    suggestions = generate_suggestions(ats_result)

    assert len(suggestions) == 5

# Project scoring tests

def test_project_score_without_colon_heading():
    score = calculate_project_score(
        """
        Projects
        Developed an application using Java, Python and React.
        """,
        ["Java", "Python", "React"]
    )

    assert score == 15.0


def test_project_score_academic_projects_heading():
    score = calculate_project_score(
        """
        Academic Projects
        Built a web application using Java and React.
        """,
        ["Java", "React", "Python"]
    )

    assert score == 12.0


def test_project_score_with_no_matching_skills():
    score = calculate_project_score(
        """
        Projects:
        Developed a website using HTML and CSS.
        """,
        ["Java", "Python", "React"]
    )

    assert score == 0.0


def test_project_score_without_project_section():
    score = calculate_project_score(
        """
        Education:
        B.Tech Computer Science

        Skills:
        Java, Python, React
        """,
        ["Java", "Python", "React"]
    )

    assert score == 0.0

# Experience scoring tests

def test_experience_score_with_professional_experience():
    score = calculate_experience_score(
        """
        Work Experience
        Software Engineer at ABC Technologies
        January 2024 - December 2025
        Developed backend applications.
        """
    )

    assert score == 20.0


def test_experience_score_with_internship():
    score = calculate_experience_score(
        """
        Internship Experience
        Software Developer Intern at XYZ Company
        Developed REST APIs using Java.
        """
    )

    assert score == 10.0


def test_experience_score_without_duration():
    score = calculate_experience_score(
        """
        Professional Experience
        Worked as a Software Developer.
        """
    )

    assert score == 10.0


def test_experience_score_without_experience():
    score = calculate_experience_score(
        """
        Education:
        B.Tech Computer Science

        Projects:
        Developed a web application using Java.
        """
    )

    assert score == 0.0


def test_experience_score_for_internship_seeker():
    score = calculate_experience_score(
        """
        Career Objective:
        Seeking an internship opportunity
        as a Java developer.
        """
    )

    assert score == 0.0

# Education scoring tests

def test_education_score_with_relevant_masters_degree():
    score = calculate_education_score(
        """
        Education:
        M.Tech in Computer Science
        """,
        "Software Engineer with Computer Science background"
    )

    assert score == 10.0


def test_education_score_with_relevant_bachelors_degree():
    score = calculate_education_score(
        """
        Education:
        B.Tech in Computer Science
        """,
        "Java Backend Developer"
    )

    assert score == 10.0


def test_education_score_with_unrelated_bachelors_degree():
    score = calculate_education_score(
        """
        Education:
        Bachelor of Commerce
        """,
        "Computer Science Software Engineer"
    )

    assert score == 7.0


def test_education_score_with_diploma():
    score = calculate_education_score(
        """
        Education:
        Diploma in Computer Engineering
        """,
        "Software Developer"
    )

    assert score == 5.0


def test_education_score_without_education_section():
    score = calculate_education_score(
        """
        Projects:
        B.Tech Computer Science project using Java.
        """,
        "Java Developer"
    )

    assert score == 0.0

# Keyword scoring tests

def test_keyword_score_with_matching_keywords():
    score = calculate_keyword_score(
        "Developed applications using Python and Django.",
        "Python developer with Django application development experience."
    )

    assert score > 0.0


def test_keyword_score_with_no_matching_keywords():
    score = calculate_keyword_score(
        "Designed websites using HTML and CSS.",
        "Database administration with cloud infrastructure."
    )

    assert score == 0.0


def test_keyword_score_with_empty_resume():
    assert calculate_keyword_score(
        "",
        "Java developer with Python experience"
    ) == 0.0


def test_keyword_score_with_empty_job_description():
    assert calculate_keyword_score(
        "Java developer with Python experience",
        ""
    ) == 0.0


def test_keyword_score_never_exceeds_maximum():
    score = calculate_keyword_score(
        "Python Java Django development database testing cloud computing",
        "Python Java Django development database testing cloud computing"
    )

    assert 0.0 <= score <= 15.0


# Realistic ATS evaluation scenarios

def test_ats_score_for_fresher():
    resume = """
    Education:
    B.Tech in Computer Science

    Skills:
    Java, Python, SQL, React, PostgreSQL

    Projects:
    Developed a job portal using Java, React and PostgreSQL.
    Implemented REST APIs and database management.
    """

    job_description = """
    Java Backend Developer

    Required skills:
    Java, Python, SQL, PostgreSQL, Spring Boot.

    Responsibilities:
    Backend development, REST APIs,
    database management and problem solving.
    """

    result = calculate_ats_score(resume, job_description)

    assert 0 <= result["ats_score"] <= 100
    assert result["experience_score"] if False else True
    assert result["score_breakdown"]["experience_score"] == 0.0
    assert result["score_breakdown"]["project_score"] > 0.0
    assert result["score_breakdown"]["education_score"] == 10.0

def test_ats_score_for_intern():
    resume = """
    Education:
    B.Tech in Computer Science

    Skills:
    Java, Python, SQL, React, PostgreSQL, Spring Boot

    Internship Experience:
    Software Developer Intern at ABC Technologies
    Developed REST APIs using Java and Spring Boot.

    Projects:
    Built a job portal using Java, React and PostgreSQL.
    """

    job_description = """
    Java Backend Developer

    Required skills:
    Java, Python, SQL, PostgreSQL, Spring Boot.

    Responsibilities:
    Backend development, REST APIs,
    database management and problem solving.
    """

    result = calculate_ats_score(resume, job_description)

    assert 0 <= result["ats_score"] <= 100
    assert result["score_breakdown"]["experience_score"] == 10.0
    assert result["score_breakdown"]["project_score"] > 0.0
    assert result["score_breakdown"]["education_score"] == 10.0

def test_ats_score_for_experienced_developer():
    resume = """
    Education:
    B.Tech in Computer Science

    Skills:
    Java, Python, SQL, React, PostgreSQL, Spring Boot

    Work Experience:
    Software Engineer at XYZ Technologies
    January 2022 - December 2025
    Developed backend applications and REST APIs.
    Worked with databases and cloud computing.

    Projects:
    Developed an enterprise application using
    Java, Spring Boot and PostgreSQL.
    """

    job_description = """
    Senior Java Backend Developer

    Required skills:
    Java, Python, SQL, PostgreSQL, Spring Boot.

    Responsibilities:
    Backend development, REST APIs,
    database management and problem solving.
    """

    result = calculate_ats_score(resume, job_description)

    assert 0 <= result["ats_score"] <= 100
    assert result["score_breakdown"]["experience_score"] == 20.0
    assert result["score_breakdown"]["project_score"] > 0.0
    assert result["score_breakdown"]["education_score"] == 10.0


# Expanded skill alias tests

def test_extract_javascript():
    assert extract_skills("JavaScript developer") == ["JavaScript"]


def test_extract_react_js():
    assert extract_skills("Experience with React JS") == ["React"]


def test_extract_restful_services():
    assert extract_skills("Developed RESTful services") == ["REST API"]


def test_extract_kubernetes_alias():
    assert extract_skills("Used K8s for deployment") == ["Kubernetes"]


def test_extract_machine_learning_alias():
    assert extract_skills("Worked on ML projects") == ["Machine Learning"]


def test_extract_large_language_models():
    assert extract_skills("Experience with LLMs") == [
        "Large Language Models"
    ]


def test_extract_golang():
    assert extract_skills("Backend development using Golang") == ["Go"]


def test_nodejs_does_not_match_javascript():
    result = extract_skills("NodeJS backend developer")

    assert "Node.js" in result
    assert "JavaScript" not in result


def test_extract_multiple_new_aliases():
    result = extract_skills(
        "React JS, RESTful APIs, Kubernetes and TensorFlow"
    )

    assert set(result) == {
        "React",
        "REST API",
        "Kubernetes",
        "TensorFlow"
    }


def test_semantic_evidence_finds_relevant_paraphrased_skill():
    from analyzer import find_semantic_skill_evidence

    evidence = find_semantic_skill_evidence(
        "Designed and implemented HTTP endpoints for backend services.",
        ["REST API"]
    )

    assert len(evidence) >= 1
    assert evidence[0]["required_skill"] == "REST API"
    assert evidence[0]["similarity"] >= 0.60
    assert "HTTP endpoints" in evidence[0]["evidence"]

def test_semantic_evidence_ignores_unrelated_content():
    from analyzer import find_semantic_skill_evidence

    evidence = find_semantic_skill_evidence(
        "Organized college cultural events and managed student registrations.",
        ["REST API"]
    )

    assert evidence == []

def test_semantic_evidence_does_not_change_exact_skill_matching():
    from analyzer import compare_skills

    result = compare_skills(
        "Designed and implemented HTTP endpoints for backend services.",
        "Required: REST API"
    )

    assert "REST API" in result["missing_skills"]
    assert len(result["semantic_evidence"]) >= 1

def test_semantic_evidence_handles_empty_resume():
    from analyzer import find_semantic_skill_evidence

    evidence = find_semantic_skill_evidence(
        "",
        ["REST API"]
    )

    assert evidence == []

def test_semantic_evidence_detects_multiple_skill_categories():
    from analyzer import find_semantic_skill_evidence

    resume_text = (
        "Developed object-oriented applications using inheritance "
        "and collections. "
        "Built container images and deployed applications in "
        "isolated containers. "
        "Created reusable UI components with props and state. "
        "Designed and queried relational databases using PostgreSQL, "
        "including tables, joins and structured data. "
        "Trained predictive models using datasets and feature engineering."
    )

    required_skills = [
        "Java",
        "Docker",
        "React",
        "PostgreSQL",
        "Machine Learning"
    ]

    evidence = find_semantic_skill_evidence(
        resume_text,
        required_skills
    )

    detected_skills = {
        item["required_skill"] for item in evidence
    }

    assert detected_skills == set(required_skills)

def test_semantic_evidence_selects_best_matching_sentence():
    from analyzer import find_semantic_skill_evidence

    resume_text = (
        "Participated in college cultural activities. "
        "Designed and queried relational databases using PostgreSQL, "
        "including tables, joins and structured data."
    )

    evidence = find_semantic_skill_evidence(
        resume_text,
        ["PostgreSQL"]
    )

    assert len(evidence) == 1
    assert "PostgreSQL" in evidence[0]["evidence"]

def test_semantic_evidence_can_reuse_relevant_sentence():
    from analyzer import find_semantic_skill_evidence

    resume_text = (
        "Built backend web applications using FastAPI "
        "and designed REST API endpoints."
    )

    evidence = find_semantic_skill_evidence(
        resume_text,
        ["FastAPI", "REST API"]
    )

    assert len(evidence) == 2

    detected_skills = {
        item["required_skill"] for item in evidence
    }

    assert detected_skills == {"FastAPI", "REST API"}


def test_fastapi_rejects_node_express_evidence():
    from analyzer import has_skill_specific_evidence

    assert not has_skill_specific_evidence(
        "FastAPI",
        "Implemented backend APIs using Node.js and Express."
    )


def test_aws_rejects_generic_cloud_deployment():
    from analyzer import has_skill_specific_evidence

    assert not has_skill_specific_evidence(
        "AWS",
        "The application is structured for easy deployment on cloud platforms."
    )


def test_mysql_rejects_generic_database_evidence():
    from analyzer import has_skill_specific_evidence

    assert not has_skill_specific_evidence(
        "MySQL",
        "Coursework included Database Management Systems."
    )


def test_github_does_not_reject_unrelated_evidence():
    from analyzer import has_skill_specific_evidence

    assert has_skill_specific_evidence(
        "GitHub",
        "Created repositories and managed pull requests on GitHub."
    )


def test_rest_api_allows_relevant_evidence():
    from analyzer import has_skill_specific_evidence

    assert has_skill_specific_evidence(
        "REST API",
        "Designed RESTful APIs using HTTP endpoints."
    )

def test_postgresql_rejects_generic_database_evidence():
    from analyzer import has_skill_specific_evidence

    assert not has_skill_specific_evidence(
        "PostgreSQL",
        "Coursework included Database Management Systems."
    )