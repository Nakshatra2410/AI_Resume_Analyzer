const API_BASE_URL = import.meta.env.VITE_API_BASE_URL

// Register a new user
export async function registerUser(name, email, password) {
    const response = await fetch(
        `${API_BASE_URL}/api/v1/users/register`,
        {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                name,
                email,
                password,
            }),
        }
    )

    const data = await response.json()

    if(!response.ok) {
        throw new Error(data.detail || 'Registration failed')
    }

    return data
}

// Login user
export async function loginUser(email, password) {
    const response = await fetch(
        `${API_BASE_URL}/api/v1/users/login`,
        {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                email,
                password,
            }),
        }
    )

    const data = await response.json()

    if(!response.ok) {
        throw new Error(data.detail || 'Login failed')
    }

    return data
}

// Get currently authenticated user
export async function getCurrentUser(token) {
    const response = await fetch(
        `${API_BASE_URL}/api/v1/users/me`,
        {
            method: 'GET',
            headers: {
                Authorization: `Bearer ${token}`,
            },
        }
    )

    const data = await response.json()

    if(!response.ok) {
        throw new Error(data.detail || 'Unable to fetch user profile')
    }

    return data
}

//Upload resume
export async function uploadResume(file, token) {
    const formData = new FormData()

    formData.append('file', file)

    const response = await fetch(
        `${API_BASE_URL}/api/v1/resumes`,
        {
            method: 'POST',
            headers: {
                Authorization: `Bearer ${token}`,
            },
            body: formData,
        }
    )

    const data = await response.json()

    if(!response.ok) {
        throw new Error(data.detail || 'Resume upload failed')
    }
    
    return data
}

// Get all resumes uploaded by the current user
export async function getMyResumes(token) {
    const response = await fetch(
        `${API_BASE_URL}/api/v1/resumes`,
        {
            method: 'GET',
            headers: {
                Authorization: `Bearer ${token}`,
            },
        }
    )

    const data = await response.json()

    if(!response.ok) {
        throw new Error(data.detail || 'Unable to fetch resumes')
    }

    return data
}

export async function createAnalysis(resumeId, jobDescription, token) {
    const response = await fetch(
        `${API_BASE_URL}/api/v1/analyses`,
        {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                Authorization: `Bearer ${token}`,
            },
            body: JSON.stringify({
                resume_id: resumeId,
                job_description: jobDescription,
            }),
        }
    );

    const data = await response.json();

    if(!response.ok) {
        throw new Error(data.detail || 'Failed to analyze resume');
    }

    return data;
}


// Get all analyses saved by the current user
export async function getMyAnalyses(token) {
    const response = await fetch(
        `${API_BASE_URL}/api/v1/analyses`,
        {
            method: 'GET',
            headers: {
                Authorization: `Bearer ${token}`,
            },
        }
    );

    const data = await response.json();

    if (!response.ok) {
        throw new Error(data.detail || 'Unable to fetch analysis history');
    }

    return data;
}


// Get one complete saved analysis by ID
export async function getAnalysisById(analysisId, token) {
    const response = await fetch(
        `${API_BASE_URL}/api/v1/analyses/${analysisId}`,
        {
            method: 'GET',
            headers: {
                Authorization: `Bearer ${token}`,
            },
        }
    );

    const data = await response.json();

    if (!response.ok) {
        throw new Error(data.detail || 'Unable to fetch analysis details');
    }

    return data;
}

// Delete a resume uploaded by the current user
export async function deleteResume(resumeId, token) {
    const response = await fetch(
        `${API_BASE_URL}/api/v1/resumes/${resumeId}`,
        {
            method: 'DELETE',
            headers: {
                Authorization: `Bearer ${token}`,
            },
        }
    );

    const data = await response.json();

    if (!response.ok) {
        throw new Error(data.detail || 'Unable to delete resume');
    }

    return data;
}