
from pydantic import BaseModel, EmailStr, Field, field_validator


class UserCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)

    @field_validator("name")
    @classmethod
    def validate_name(cls, value: str) -> str:
        value = value.strip()

        if not value:
            raise ValueError("Name cannot be empty")

        return value


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class AnalysisCreate(BaseModel):
    resume_id: int = Field(gt=0)

    job_description: str = Field(
        min_length=20,
        description="Job description to compare with resume"
    )

    @field_validator("job_description")
    @classmethod
    def validate_job_description(cls, value: str) -> str:
        value = value.strip()

        if len(value) < 20:
            raise ValueError(
                "Job description must contain at least 20 characters"
            )

        return value
