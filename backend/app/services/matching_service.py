import json

from pydantic import ValidationError

from app.core.config import GROQ_MODEL
from app.services.llm_service import client
from app.prompts.matching_prompt import build_matching_prompt
from app.schemas.matching import JDMatchResult


def match_job_description(
    profile: dict,
    jd_analysis: dict
) -> JDMatchResult:

    prompt = build_matching_prompt(
        profile=profile,
        jd_analysis=jd_analysis
    )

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
        response_format={"type": "json_object"}
    )

    response = completion.choices[0].message.content

    if not response:
        raise ValueError("Groq returned an empty matching response.")

    try:
        result = json.loads(response)

        validated_result = JDMatchResult.model_validate(result)

        return validated_result

    except json.JSONDecodeError as error:
        raise ValueError("Groq returned invalid JSON.") from error

    except ValidationError as error:
     print("JD MATCHING VALIDATION ERRORS:")
     print(error.errors())

    raise ValueError(
        "Matching result does not match the required schema."
    ) from error