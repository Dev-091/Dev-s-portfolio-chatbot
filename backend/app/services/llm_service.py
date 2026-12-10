
from groq import Groq

from app.core.config import (
    GROQ_API_KEY,
    GROQ_MODEL,
    validate_settings
)

validate_settings()

client = Groq(api_key=GROQ_API_KEY)


def generate_response(
    system_prompt: str,
    user_message: str,
    conversation_history: list
) -> str:
    """
    Generate an AI response using previous conversation context.
    """

    messages = [
        {
            "role": "system",
            "content": system_prompt
        }
    ]

    # Add previous conversation messages
    messages.extend(conversation_history)

    # Add the latest recruiter question
    messages.append({
        "role": "user",
        "content": user_message
    })

    completion = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=messages,
        temperature=0.2,
        max_completion_tokens=1000
    )

    return completion.choices[0].message.content or ""
