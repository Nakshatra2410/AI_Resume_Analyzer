import pymupdf


def test_upload_resume_success(client, monkeypatch, tmp_path):
    # Use a temporary directory for uploaded test files
    monkeypatch.setattr("main.UPLOAD_DIR", tmp_path)

    # Register a test user
    client.post(
        "/api/v1/users/register",
        json={
            "name": "Resume Test User",
            "email": "resume@example.com",
            "password": "StrongPassword@123"
        }
    )

    # Login and obtain JWT token
    login_response = client.post(
        "/api/v1/users/login",
        json={
            "email": "resume@example.com",
            "password": "StrongPassword@123"
        }
    )

    token = login_response.json()["access_token"]

    # Generate a sample PDF in memory
    document = pymupdf.open()
    page = document.new_page()
    page.insert_text(
        (50, 50),
        "John Doe\nSoftware Developer\nSkills: Java, Python, SQL"
    )

    pdf_content = document.tobytes()
    document.close()

    # Upload the PDF
    response = client.post(
        "/api/v1/resumes",
        headers={
            "Authorization": f"Bearer {token}"
        },
        files={
            "file": (
                "sample_resume.pdf",
                pdf_content,
                "application/pdf"
            )
        }
    )

    assert response.status_code == 201

    data = response.json()

    assert data["message"] == "Resume uploaded successfully"
    assert data["filename"] == "sample_resume.pdf"
    assert "resume_id" in data
    assert "John Doe" in data["extracted_text"]
    assert "Java" in data["extracted_text"]

    # Verify that the PDF was saved
    saved_files = list(tmp_path.glob("*.pdf"))
    assert len(saved_files) == 1

def test_upload_resume_invalid_file_type(client):
    # Register and log in
    client.post(
        "/api/v1/users/register",
        json={
            "name": "File Test User",
            "email": "filetest@example.com",
            "password": "StrongPassword@123"
        }
    )

    login_response = client.post(
        "/api/v1/users/login",
        json={
            "email": "filetest@example.com",
            "password": "StrongPassword@123"
        }
    )

    token = login_response.json()["access_token"]

    # Attempt to upload a text file
    response = client.post(
        "/api/v1/resumes",
        headers={
            "Authorization": f"Bearer {token}"
        },
        files={
            "file": (
                "resume.txt",
                b"This is not a PDF",
                "text/plain"
            )
        }
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Only PDF files are allowed"

def test_upload_resume_empty_file(client):
    # Register and log in
    client.post(
        "/api/v1/users/register",
        json={
            "name": "Empty File User",
            "email": "emptyfile@example.com",
            "password": "StrongPassword@123"
        }
    )

    login_response = client.post(
        "/api/v1/users/login",
        json={
            "email": "emptyfile@example.com",
            "password": "StrongPassword@123"
        }
    )

    token = login_response.json()["access_token"]

    # Upload an empty PDF
    response = client.post(
        "/api/v1/resumes",
        headers={
            "Authorization": f"Bearer {token}"
        },
        files={
            "file": (
                "empty.pdf",
                b"",
                "application/pdf"
            )
        }
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Uploaded file is empty"

def test_upload_resume_exceeds_size_limit(client):
    # Register and log in
    client.post(
        "/api/v1/users/register",
        json={
            "name": "Large File User",
            "email": "largefile@example.com",
            "password": "StrongPassword@123"
        }
    )

    login_response = client.post(
        "/api/v1/users/login",
        json={
            "email": "largefile@example.com",
            "password": "StrongPassword@123"
        }
    )

    token = login_response.json()["access_token"]

    # Create content larger than 5 MB
    large_content = b"A" * (5 * 1024 * 1024 + 1)

    response = client.post(
        "/api/v1/resumes",
        headers={
            "Authorization": f"Bearer {token}"
        },
        files={
            "file": (
                "large_resume.pdf",
                large_content,
                "application/pdf"
            )
        }
    )

    assert response.status_code == 413
    assert response.json()["detail"] == "File size must not exceed 5MB"

def test_upload_resume_corrupted_pdf(client):
    # Register and log in
    client.post(
        "/api/v1/users/register",
        json={
            "name": "Corrupted PDF User",
            "email": "corrupted@example.com",
            "password": "StrongPassword@123"
        }
    )

    login_response = client.post(
        "/api/v1/users/login",
        json={
            "email": "corrupted@example.com",
            "password": "StrongPassword@123"
        }
    )

    token = login_response.json()["access_token"]

    # Upload invalid PDF content
    response = client.post(
        "/api/v1/resumes",
        headers={
            "Authorization": f"Bearer {token}"
        },
        files={
            "file": (
                "corrupted.pdf",
                b"This is not a valid PDF document",
                "application/pdf"
            )
        }
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Invalid or corrupted PDF file"

def test_upload_resume_without_readable_text(client, monkeypatch, tmp_path):
    monkeypatch.setattr("main.UPLOAD_DIR", tmp_path)

    # Register and log in
    client.post(
        "/api/v1/users/register",
        json={
            "name": "Blank PDF User",
            "email": "blankpdf@example.com",
            "password": "StrongPassword@123"
        }
    )

    login_response = client.post(
        "/api/v1/users/login",
        json={
            "email": "blankpdf@example.com",
            "password": "StrongPassword@123"
        }
    )

    token = login_response.json()["access_token"]

    # Generate a valid PDF containing a blank page
    document = pymupdf.open()
    document.new_page()
    pdf_content = document.tobytes()
    document.close()

    response = client.post(
        "/api/v1/resumes",
        headers={
            "Authorization": f"Bearer {token}"
        },
        files={
            "file": (
                "blank.pdf",
                pdf_content,
                "application/pdf"
            )
        }
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "No readable text found in PDF"

    # Confirm that no file was saved
    assert list(tmp_path.glob("*.pdf")) == []

def test_upload_resume_password_protected_pdf(client, monkeypatch, tmp_path):
    monkeypatch.setattr("main.UPLOAD_DIR", tmp_path)

    # Register and log in
    client.post(
        "/api/v1/users/register",
        json={
            "name": "Protected PDF User",
            "email": "protectedpdf@example.com",
            "password": "StrongPassword@123"
        }
    )

    login_response = client.post(
        "/api/v1/users/login",
        json={
            "email": "protectedpdf@example.com",
            "password": "StrongPassword@123"
        }
    )

    token = login_response.json()["access_token"]

    # Generate an encrypted PDF
    document = pymupdf.open()
    page = document.new_page()
    page.insert_text((50, 50), "Protected resume")

    pdf_content = document.tobytes(
        encryption=pymupdf.PDF_ENCRYPT_AES_256,
        owner_pw="owner123",
        user_pw="user123"
    )
    document.close()

    response = client.post(
        "/api/v1/resumes",
        headers={
            "Authorization": f"Bearer {token}"
        },
        files={
            "file": (
                "protected.pdf",
                pdf_content,
                "application/pdf"
            )
        }
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Password-protected PDFs are not supported"

    # Confirm the rejected PDF was not saved
    assert list(tmp_path.glob("*.pdf")) == []

def test_get_my_resumes(client, monkeypatch, tmp_path):
    monkeypatch.setattr("main.UPLOAD_DIR", tmp_path)

    # Register a user
    client.post(
        "/api/v1/users/register",
        json={
            "name": "History Test User",
            "email": "history@example.com",
            "password": "StrongPassword@123"
        }
    )

    # Login
    login_response = client.post(
        "/api/v1/users/login",
        json={
            "email": "history@example.com",
            "password": "StrongPassword@123"
        }
    )

    token = login_response.json()["access_token"]

    # Generate a sample PDF
    document = pymupdf.open()
    page = document.new_page()
    page.insert_text((50, 50), "Resume History Test")
    pdf_content = document.tobytes()
    document.close()

    # Upload the resume
    upload_response = client.post(
        "/api/v1/resumes",
        headers={"Authorization": f"Bearer {token}"},
        files={
            "file": (
                "history_resume.pdf",
                pdf_content,
                "application/pdf"
            )
        }
    )

    assert upload_response.status_code == 201

    uploaded_resume_id = upload_response.json()["resume_id"]

    # Retrieve resume history
    history_response = client.get(
        "/api/v1/resumes",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert history_response.status_code == 200

    data = history_response.json()

    assert data["total_resumes"] == 1
    assert len(data["resumes"]) == 1
    assert data["resumes"][0]["resume_id"] == uploaded_resume_id
    assert data["resumes"][0]["filename"] == "history_resume.pdf"
    assert "uploaded_at" in data["resumes"][0]

def test_users_cannot_access_each_others_resumes(
    client, monkeypatch, tmp_path
):
    monkeypatch.setattr("main.UPLOAD_DIR", tmp_path)

    # Register User A
    client.post(
        "/api/v1/users/register",
        json={
            "name": "User A",
            "email": "usera@example.com",
            "password": "StrongPassword@123"
        }
    )

    # Login User A
    login_a = client.post(
        "/api/v1/users/login",
        json={
            "email": "usera@example.com",
            "password": "StrongPassword@123"
        }
    )

    token_a = login_a.json()["access_token"]

    # Generate a sample PDF
    document = pymupdf.open()
    page = document.new_page()
    page.insert_text((50, 50), "Private resume belonging to User A")
    pdf_content = document.tobytes()
    document.close()

    # User A uploads a resume
    upload_response = client.post(
        "/api/v1/resumes",
        headers={"Authorization": f"Bearer {token_a}"},
        files={
            "file": (
                "private_resume_A.pdf",
                pdf_content,
                "application/pdf"
            )
        }
    )

    assert upload_response.status_code == 201

    # Register User B
    client.post(
        "/api/v1/users/register",
        json={
            "name": "User B",
            "email": "userb@example.com",
            "password": "StrongPassword@123"
        }
    )

    # Login User B
    login_b = client.post(
        "/api/v1/users/login",
        json={
            "email": "userb@example.com",
            "password": "StrongPassword@123"
        }
    )

    token_b = login_b.json()["access_token"]

    # User B requests their resume history
    history_response = client.get(
        "/api/v1/resumes",
        headers={"Authorization": f"Bearer {token_b}"}
    )

    assert history_response.status_code == 200

    data = history_response.json()

    assert data["total_resumes"] == 0
    assert data["resumes"] == []

def test_delete_resume_success(client, monkeypatch, tmp_path):
    monkeypatch.setattr("main.UPLOAD_DIR", tmp_path)

    # Register user
    client.post(
        "/api/v1/users/register",
        json={
            "name": "Delete Test User",
            "email": "delete@example.com",
            "password": "StrongPassword@123"
        }
    )

    # Login
    login_response = client.post(
        "/api/v1/users/login",
        json={
            "email": "delete@example.com",
            "password": "StrongPassword@123"
        }
    )

    token = login_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # Generate a sample PDF
    document = pymupdf.open()
    page = document.new_page()
    page.insert_text((50, 50), "Resume to be deleted")

    pdf_content = document.tobytes()
    document.close()

    # Upload resume
    upload_response = client.post(
        "/api/v1/resumes",
        headers=headers,
        files={
            "file": (
                "delete_resume.pdf",
                pdf_content,
                "application/pdf"
            )
        }
    )

    assert upload_response.status_code == 201

    resume_id = upload_response.json()["resume_id"]

    # Delete resume
    delete_response = client.delete(
        f"/api/v1/resumes/{resume_id}",
        headers=headers
    )

    assert delete_response.status_code == 200

    # Verify resume history is empty
    history_response = client.get(
        "/api/v1/resumes",
        headers=headers
    )

    assert history_response.json()["total_resumes"] == 0

    # Verify uploaded PDF was removed
    assert list(tmp_path.iterdir()) == []