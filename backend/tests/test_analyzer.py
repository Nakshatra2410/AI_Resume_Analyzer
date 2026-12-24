from analyzer import ( 
    normalize_keyword, 
    extract_skills, 
    calculate_ats_score, 
    generate_suggestions, 
    calculate_project_score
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