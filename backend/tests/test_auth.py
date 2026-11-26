def test_register_user_success(client):
    response = client.post(
        "/api/v1/users/register",
        json={
            "name": "Test User",
            "email": "newuser@example.com",
            "password": "StrongPassword@123"
        }
    )

    assert response.status_code == 201

    data = response.json()

    assert data["message"] == "User registered successfully"
    assert data["name"] == "Test User"
    assert data["email"] == "newuser@example.com"
    assert "user_id" in data

def test_register_user_duplicate_email(client):
    user_data = {
        "name": "Test User",
        "email": "duplicate@example.com",
        "password": "StrongPassword@123"
    }

    # Register the user for the first time
    first_response = client.post(
        "/api/v1/users/register",
        json=user_data
    )

    assert first_response.status_code == 201

    # Try registering with the same email again
    second_response = client.post(
        "/api/v1/users/register",
        json=user_data
    )

    assert second_response.status_code == 400
    assert second_response.json()["detail"] == "Email already registered"

def test_login_user_success(client):
    # First, register a user
    registration_response = client.post(
        "/api/v1/users/register",
        json={
            "name": "Login Test User",
            "email": "login@example.com",
            "password": "StrongPassword@123"
        }
    )

    assert registration_response.status_code == 201

    # Now, log in using the same credentials
    login_response = client.post(
        "/api/v1/users/login",
        json={
            "email": "login@example.com",
            "password": "StrongPassword@123"
        }
    )

    assert login_response.status_code == 200

    data = login_response.json()

    assert data["message"] == "Login successful"
    assert data["token_type"] == "bearer"
    assert "access_token" in data
    assert len(data["access_token"]) > 0

def test_login_user_invalid_password(client):
    # Register a user
    client.post(
        "/api/v1/users/register",
        json={
            "name": "Security Test User",
            "email": "security@example.com",
            "password": "CorrectPassword@123"
        }
    )

    # Attempt login with an incorrect password
    response = client.post(
        "/api/v1/users/login",
        json={
            "email": "security@example.com",
            "password": "WrongPassword@123"
        }
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid email or password"

def test_get_current_user(client):
    # Register a user
    client.post(
        "/api/v1/users/register",
        json={
            "name": "Current User Test",
            "email": "currentuser@example.com",
            "password": "StrongPassword@123"
        }
    )

    # Login and obtain JWT token
    login_response = client.post(
        "/api/v1/users/login",
        json={
            "email": "currentuser@example.com",
            "password": "StrongPassword@123"
        }
    )

    token = login_response.json()["access_token"]

    # Access protected endpoint
    response = client.get(
        "/api/v1/users/me",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["name"] == "Current User Test"
    assert data["email"] == "currentuser@example.com"

def test_get_current_user_without_token(client):
    response = client.get("/api/v1/users/me")

    assert response.status_code == 401

def test_get_current_user_with_invalid_token(client):
    response = client.get(
        "/api/v1/users/me",
        headers={
            "Authorization": "Bearer invalid.fake.token"
        }
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid or expired access token"