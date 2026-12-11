from pydantic import BaseModel, Field


class RelevantProject(BaseModel):
    project_name: str
    relevance: str


class RelevantExperience(BaseModel):
    role: str
    company: str
    relevance: str


class JDMatchResult(BaseModel):
    overall_score: int = Field(ge=0, le=100)

    matched_skills: list[str] = Field(default_factory=list)
    missing_skills: list[str] = Field(default_factory=list)

    relevant_projects: list[RelevantProject] = Field(
        default_factory=list
    )

    relevant_experience: list[RelevantExperience] = Field(
        default_factory=list
    )

    strengths: list[str] = Field(default_factory=list)
    improvement_areas: list[str] = Field(default_factory=list)

    score_explanation: str = Field(
        min_length=10,
        description="Explain the score using evidence from the candidate profile and JD."
    )