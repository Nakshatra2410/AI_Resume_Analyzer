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