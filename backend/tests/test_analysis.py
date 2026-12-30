import pymupdf

def test_create_analysis_success(client, monkeypatch, tmp_path):
    monkeypatch.setattr("main.UPLOAD_DIR", tmp_path)

    # Register user
    client.post(
        "/api/v1/users/register",
        json={
            "name": "Analysis User",
            "email": "analysis@example.com",
            "password": "StrongPassword@123"
        }
    )

    # Login
    login_response = client.post(
        "/api/v1/users/login",
        json={
            "email": "analysis@example.com",
            "password": "StrongPassword@123"
        }
    )

    token = login_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # Create sample resume PDF
    document = pymupdf.open()
    page = document.new_page()

    page.insert_text(
        (50, 50),
        """
        John Doe
        Software Developer

        Education:
        Bachelor's Degree in Computer Science

        Work Experience:
        Software Developer Intern - 6 months

        Skills:
        Java, Python, SQL, React, Git

        Projects:
        Built a web application using React, Python and SQL.
        """
    )

    pdf_content = document.tobytes()
    document.close()

    # Upload resume
    upload_response = client.post(
        "/api/v1/resumes",
        headers=headers,
        files={
            "file": (
                "analysis_resume.pdf",
                pdf_content,
                "application/pdf"
            )
        }
    )

    assert upload_response.status_code == 201

    resume_id = upload_response.json()["resume_id"]

    # Submit job description for analysis
    analysis_response = client.post(
        "/api/v1/analyses",
        headers=headers,
        json={
            "resume_id": resume_id,
            "job_description": (
                "Looking for a Software Developer with "
                "Java, Python, SQL, React, AWS and Docker skills."
            )
        }
    )

    assert analysis_response.status_code == 201

    data = analysis_response.json()

    assert data["message"] == "Resume analyzed successfully"
    assert data["analysis_id"] is not None
    assert data["resume_id"] == resume_id

    assert 0 <= data["ats_score"] <= 100

    assert "skills_score" in data["score_breakdown"]
    assert "keyword_score" in data["score_breakdown"]
    assert "project_score" in data["score_breakdown"]
    assert "education_score" in data["score_breakdown"]
    assert "experience_score" in data["score_breakdown"]

    assert isinstance(data["resume_skills"], list)
    assert isinstance(data["required_skills"], list)
    assert isinstance(data["matched_skills"], list)
    assert isinstance(data["missing_skills"], list)
    assert isinstance(data["suggestions"], list)

    assert "Java" in data["matched_skills"]
    assert "AWS" in data["missing_skills"]

def test_create_analysis_with_invalid_resume_id(client):
    # Register user
    client.post(
        "/api/v1/users/register",
        json={
            "name": "Analysis User",
            "email": "invalidresume@example.com",
            "password": "StrongPassword@123"
        }
    )

    # Login
    login_response = client.post(
        "/api/v1/users/login",
        json={
            "email": "invalidresume@example.com",
            "password": "StrongPassword@123"
        }
    )

    token = login_response.json()["access_token"]

    # Request analysis using a nonexistent resume ID
    response = client.post(
        "/api/v1/analyses",
        headers={"Authorization": f"Bearer {token}"},
        json={
            "resume_id": 99999,
            "job_description": (
                "Looking for a Java developer with Python and SQL skills."
            )
        }
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Resume not found"

def test_user_cannot_analyze_another_users_resume(
    client, monkeypatch, tmp_path
):
    monkeypatch.setattr("main.UPLOAD_DIR", tmp_path)

    # Register User A
    client.post(
        "/api/v1/users/register",
        json={
            "name": "User A",
            "email": "owner@example.com",
            "password": "StrongPassword@123"
        }
    )

    # Login User A
    login_a = client.post(
        "/api/v1/users/login",
        json={
            "email": "owner@example.com",
            "password": "StrongPassword@123"
        }
    )

    token_a = login_a.json()["access_token"]
    headers_a = {"Authorization": f"Bearer {token_a}"}

    # Create a sample PDF
    document = pymupdf.open()
    page = document.new_page()
    page.insert_text((50, 50), "Private resume belonging to User A")
    pdf_content = document.tobytes()
    document.close()

    # User A uploads the resume
    upload_response = client.post(
        "/api/v1/resumes",
        headers=headers_a,
        files={
            "file": (
                "private_resume.pdf",
                pdf_content,
                "application/pdf"
            )
        }
    )

    assert upload_response.status_code == 201

    resume_id = upload_response.json()["resume_id"]

    # Register User B
    client.post(
        "/api/v1/users/register",
        json={
            "name": "User B",
            "email": "attacker@example.com",
            "password": "StrongPassword@123"
        }
    )

    # Login User B
    login_b = client.post(
        "/api/v1/users/login",
        json={
            "email": "attacker@example.com",
            "password": "StrongPassword@123"
        }
    )

    token_b = login_b.json()["access_token"]
    headers_b = {"Authorization": f"Bearer {token_b}"}

    # User B tries to analyze User A's resume
    response = client.post(
        "/api/v1/analyses",
        headers=headers_b,
        json={
            "resume_id": resume_id,
            "job_description": (
                "Looking for a Java developer with Python and SQL skills."
            )
        }
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Resume not found"

def test_create_analysis_with_short_job_description(client):
    # Register user
    client.post(
        "/api/v1/users/register",
        json={
            "name": "Validation User",
            "email": "validation@example.com",
            "password": "StrongPassword@123"
        }
    )

    # Login
    login_response = client.post(
        "/api/v1/users/login",
        json={
            "email": "validation@example.com",
            "password": "StrongPassword@123"
        }
    )

    token = login_response.json()["access_token"]

    # Submit a job description shorter than 20 characters
    response = client.post(
        "/api/v1/analyses",
        headers={"Authorization": f"Bearer {token}"},
        json={
            "resume_id": 1,
            "job_description": "Java developer"
        }
    )

    assert response.status_code == 422

def test_get_my_analyses(client, monkeypatch, tmp_path):
    monkeypatch.setattr("main.UPLOAD_DIR", tmp_path)

    # Register user
    client.post(
        "/api/v1/users/register",
        json={
            "name": "History User",
            "email": "analysis_history@example.com",
            "password": "StrongPassword@123"
        }
    )

    # Login
    login_response = client.post(
        "/api/v1/users/login",
        json={
            "email": "analysis_history@example.com",
            "password": "StrongPassword@123"
        }
    )

    token = login_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # Create sample PDF
    document = pymupdf.open()
    page = document.new_page()

    page.insert_text(
        (50, 50),
        """
        John Doe
        Software Developer

        Education:
        Bachelor's Degree in Computer Science

        Work Experience:
        Software Developer Intern - 6 months

        Skills:
        Java, Python, SQL, React, Git

        Projects:
        Built a web application using React, Python and SQL.
        """
    )

    pdf_content = document.tobytes()
    document.close()

    # Upload resume
    upload_response = client.post(
        "/api/v1/resumes",
        headers=headers,
        files={
            "file": (
                "history_resume.pdf",
                pdf_content,
                "application/pdf"
            )
        }
    )

    assert upload_response.status_code == 201

    resume_id = upload_response.json()["resume_id"]

    # Create analysis
    analysis_response = client.post(
        "/api/v1/analyses",
        headers=headers,
        json={
            "resume_id": resume_id,
            "job_description": (
                "Looking for a Software Developer with "
                "Java, Python, SQL, React, AWS and Docker skills."
            )
        }
    )

    assert analysis_response.status_code == 201

    analysis_id = analysis_response.json()["analysis_id"]

    # Retrieve analysis history
    history_response = client.get(
        "/api/v1/analyses",
        headers=headers
    )

    assert history_response.status_code == 200

    data = history_response.json()

    assert data["total_analyses"] == 1
    assert len(data["analyses"]) == 1

    analysis = data["analyses"][0]

    assert analysis["analysis_id"] == analysis_id
    assert analysis["resume_id"] == resume_id
    assert analysis["resume_filename"] == "history_resume.pdf"

    assert 0 <= analysis["skill_match_score"] <= 100
    assert isinstance(analysis["score_breakdown"], dict)
    assert isinstance(analysis["matched_skills"], list)
    assert isinstance(analysis["missing_skills"], list)
    assert "created_at" in analysis

def test_get_analysis_by_id(client, monkeypatch, tmp_path):
    monkeypatch.setattr("main.UPLOAD_DIR", tmp_path)

    # Register user
    client.post(
        "/api/v1/users/register",
        json={
            "name": "Detail User",
            "email": "analysis_detail@example.com",
            "password": "StrongPassword@123"
        }
    )

    # Login
    login_response = client.post(
        "/api/v1/users/login",
        json={
            "email": "analysis_detail@example.com",
            "password": "StrongPassword@123"
        }
    )

    token = login_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # Create sample PDF
    document = pymupdf.open()
    page = document.new_page()

    page.insert_text(
        (50, 50),
        """
        John Doe
        Software Developer

        Education:
        Bachelor's Degree in Computer Science

        Work Experience:
        Software Developer Intern - 6 months

        Skills:
        Java, Python, SQL, React, Git

        Projects:
        Built a web application using React, Python and SQL.
        """
    )

    pdf_content = document.tobytes()
    document.close()

    # Upload resume
    upload_response = client.post(
        "/api/v1/resumes",
        headers=headers,
        files={
            "file": (
                "detail_resume.pdf",
                pdf_content,
                "application/pdf"
            )
        }
    )

    assert upload_response.status_code == 201

    resume_id = upload_response.json()["resume_id"]

    # Create analysis
    analysis_response = client.post(
        "/api/v1/analyses",
        headers=headers,
        json={
            "resume_id": resume_id,
            "job_description": (
                "Looking for a Software Developer with "
                "Java, Python, SQL, React, AWS and Docker skills."
            )
        }
    )

    assert analysis_response.status_code == 201

    analysis_id = analysis_response.json()["analysis_id"]

    # Retrieve individual analysis
    detail_response = client.get(
        f"/api/v1/analyses/{analysis_id}",
        headers=headers
    )

    assert detail_response.status_code == 200

    data = detail_response.json()

    assert data["analysis_id"] == analysis_id
    assert data["resume_id"] == resume_id

    assert "job_description" in data
    assert "Software Developer" in data["job_description"]

    assert 0 <= data["skill_match_score"] <= 100

    assert isinstance(data["score_breakdown"], dict)
    assert isinstance(data["matched_skills"], list)
    assert isinstance(data["missing_skills"], list)
    assert isinstance(data["suggestions"], list)

    assert "created_at" in data

def test_get_analysis_with_invalid_id(client):
    # Register user
    client.post(
        "/api/v1/users/register",
        json={
            "name": "Invalid Analysis User",
            "email": "invalid_analysis@example.com",
            "password": "StrongPassword@123"
        }
    )

    # Login
    login_response = client.post(
        "/api/v1/users/login",
        json={
            "email": "invalid_analysis@example.com",
            "password": "StrongPassword@123"
        }
    )

    token = login_response.json()["access_token"]

    # Request nonexistent analysis
    response = client.get(
        "/api/v1/analyses/99999",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Analysis not found"

def test_user_cannot_access_another_users_analysis(
    client, monkeypatch, tmp_path
):
    monkeypatch.setattr("main.UPLOAD_DIR", tmp_path)

    # Register User A
    client.post(
        "/api/v1/users/register",
        json={
            "name": "User A",
            "email": "analysis_owner@example.com",
            "password": "StrongPassword@123"
        }
    )

    # Login User A
    login_a = client.post(
        "/api/v1/users/login",
        json={
            "email": "analysis_owner@example.com",
            "password": "StrongPassword@123"
        }
    )

    token_a = login_a.json()["access_token"]
    headers_a = {"Authorization": f"Bearer {token_a}"}

    # Create sample PDF
    document = pymupdf.open()
    page = document.new_page()
    page.insert_text(
        (50, 50),
        "Software Developer\nSkills: Java, Python, SQL"
    )

    pdf_content = document.tobytes()
    document.close()

    # Upload resume as User A
    upload_response = client.post(
        "/api/v1/resumes",
        headers=headers_a,
        files={
            "file": (
                "user_a_resume.pdf",
                pdf_content,
                "application/pdf"
            )
        }
    )

    assert upload_response.status_code == 201

    resume_id = upload_response.json()["resume_id"]

    # Create analysis as User A
    analysis_response = client.post(
        "/api/v1/analyses",
        headers=headers_a,
        json={
            "resume_id": resume_id,
            "job_description": (
                "Looking for a Software Developer with "
                "Java, Python and SQL skills."
            )
        }
    )

    assert analysis_response.status_code == 201

    analysis_id = analysis_response.json()["analysis_id"]

    # Register User B
    client.post(
        "/api/v1/users/register",
        json={
            "name": "User B",
            "email": "analysis_attacker@example.com",
            "password": "StrongPassword@123"
        }
    )

    # Login User B
    login_b = client.post(
        "/api/v1/users/login",
        json={
            "email": "analysis_attacker@example.com",
            "password": "StrongPassword@123"
        }
    )

    token_b = login_b.json()["access_token"]
    headers_b = {"Authorization": f"Bearer {token_b}"}

    # User B attempts to retrieve User A's analysis
    response = client.get(
        f"/api/v1/analyses/{analysis_id}",
        headers=headers_b
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Analysis not found"

def test_prevent_duplicate_analysis(
    client, monkeypatch, tmp_path
):
    monkeypatch.setattr("main.UPLOAD_DIR", tmp_path)

    # Register user
    client.post(
        "/api/v1/users/register",
        json={
            "name": "Duplicate Test User",
            "email": "duplicate@example.com",
            "password": "StrongPassword@123"
        }
    )

    # Login
    login_response = client.post(
        "/api/v1/users/login",
        json={
            "email": "duplicate@example.com",
            "password": "StrongPassword@123"
        }
    )

    token = login_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # Create sample resume
    document = pymupdf.open()
    page = document.new_page()
    page.insert_text(
        (50, 50),
        "Software Developer\nSkills: Java, Python, SQL"
    )
    pdf_content = document.tobytes()
    document.close()

    # Upload resume
    upload_response = client.post(
        "/api/v1/resumes",
        headers=headers,
        files={
            "file": (
                "duplicate_resume.pdf",
                pdf_content,
                "application/pdf"
            )
        }
    )

    assert upload_response.status_code == 201
    resume_id = upload_response.json()["resume_id"]

    job_description = (
        "Looking for a Software Developer with "
        "Java, Python, SQL and React skills."
    )

    # First analysis should succeed
    first_response = client.post(
        "/api/v1/analyses",
        headers=headers,
        json={
            "resume_id": resume_id,
            "job_description": job_description
        }
    )

    assert first_response.status_code == 201

    # Repeating the same analysis should be rejected
    duplicate_response = client.post(
        "/api/v1/analyses",
        headers=headers,
        json={
            "resume_id": resume_id,
            "job_description": job_description
        }
    )

    assert duplicate_response.status_code == 409
    assert duplicate_response.json()["detail"] == (
        "This resume has already been scanned for this job description."
    )

    # A different job description should be allowed
    different_response = client.post(
        "/api/v1/analyses",
        headers=headers,
        json={
            "resume_id": resume_id,
            "job_description": (
                "Looking for a backend developer with "
                "FastAPI, PostgreSQL and Docker skills."
            )
        }
    )

    assert different_response.status_code == 201