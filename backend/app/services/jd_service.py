
import json

from pydantic import ValidationError

from app.core.config import GROQ_MODEL
from app.services.llm_service import client
from app.prompts.jd_prompt import build_jd_prompt
from app.schemas.jd import JDAnalysis


def analyze_job_description(job_description: str) -> JDAnalysis:
    """
    Extract structured requirements from a job description.
    """

    # Build extraction prompt
    prompt = build_jd_prompt(job_description)

    # Send request to Groq
    completion = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.1,
        max_completion_tokens=2000,
        response_format={
            "type": "json_object"
        }
    )

    # Extract generated content
    response = completion.choices[0].message.content

    if not response:
        raise ValueError("Groq returned an empty response.")

    # Parse and validate JSON
    try:
        extracted_data = json.loads(response)

        validated_data = JDAnalysis.model_validate(
            extracted_data
        )

        return validated_data

    except json.JSONDecodeError as error:
        raise ValueError(
            "Groq returned invalid JSON."
        ) from error

    except ValidationError as error:
        raise ValueError(
            "Extracted JD data does not match the required schema."
        ) from error
