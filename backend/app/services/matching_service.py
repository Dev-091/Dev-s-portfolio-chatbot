
import json

from pydantic import ValidationError

from app.core.config import GROQ_MODEL
from app.services.llm_service import client
from app.prompts.matching_prompt import build_matching_prompt
from app.schemas.matching import JDMatchResult


MAX_ATTEMPTS = 2


def match_job_description(
    profile: dict,
    jd_analysis: dict
) -> JDMatchResult:

    prompt = build_matching_prompt(
        profile=profile,
        jd_analysis=jd_analysis
    )

    messages = [
        {
            "role": "user",
            "content": prompt
        }
    ]

    last_error = None

    for attempt in range(MAX_ATTEMPTS):

        completion = client.chat.completions.create(
            model=GROQ_MODEL,
            messages=messages,
            temperature=0.1,
            max_completion_tokens=3000,
            response_format={"type": "json_object"}
        )

        response = completion.choices[0].message.content

        if not response:
            last_error = "Groq returned an empty response."

        else:
            try:
                result = json.loads(response)

                validated_result = JDMatchResult.model_validate(result)

                return validated_result

            except json.JSONDecodeError as error:
                last_error = "Groq returned invalid JSON."

            except ValidationError as error:
                print("JD MATCHING VALIDATION ERRORS:")
                print(error.errors())

                last_error = str(error)

        # Retry only once with validation feedback
        if attempt < MAX_ATTEMPTS - 1:

            messages.append({
                "role": "assistant",
                "content": response or ""
            })

            messages.append({
                "role": "user",
                "content": (
                    "Your previous response did not satisfy the required "
                    "JSON schema.\n"
                    f"Validation issue: {last_error}\n\n"
                    "Generate a corrected complete JSON object. "
                    "Include every required field, including "
                    "score_explanation, strengths, improvement_areas, "
                    "relevant_projects and relevant_experience. "
                    "Do not change the evaluation rules or invent evidence. "
                    "Return JSON only."
                )
            })

    raise ValueError(
        "Unable to generate a valid matching result after retry."
    )
