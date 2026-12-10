
from typing import Optional

from pydantic import BaseModel, Field


class JDRequest(BaseModel):
    session_id: Optional[str] = Field(
        default=None,
        max_length=100
    )

    job_description: str = Field(
        min_length=50,
        max_length=15000,
        description="Full job description pasted by recruiter"
    )


class JDAnalysis(BaseModel):
    """
    Structured information extracted from a job description.
    """

    job_title: Optional[str] = None

    company: Optional[str] = None

    required_skills: list[str] = Field(
        default_factory=list
    )

    preferred_skills: list[str] = Field(
        default_factory=list
    )

    responsibilities: list[str] = Field(
        default_factory=list
    )

    technical_requirements: list[str] = Field(
        default_factory=list
    )

    qualifications: list[str] = Field(
        default_factory=list
    )

    experience_required: Optional[str] = None

    education_required: Optional[str] = None
