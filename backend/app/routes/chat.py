
from fastapi import APIRouter, HTTPException

from app.schemas.chat import ChatRequest
from app.services.profile_service import get_profile
from app.services.llm_service import generate_response
from app.services.session_service import (
    create_session,
    get_session,
    get_conversation_history,
    add_message
)
from app.prompts.system_prompt import build_system_prompt
from app.services.session_service import get_jd_context

router = APIRouter(
    prefix="/chat",
    tags=["Chat"]
)


@router.post("/session")
def start_session():
    """
    Create a new recruiter conversation session.
    """

    session_id = create_session()

    return {
        "session_id": session_id,
        "message": "New conversation session created."
    }


@router.post("/")
def chat(request: ChatRequest):

    try:
        # Create a new session if no session ID is provided
        if request.session_id is None:
            session_id = create_session()

        else:
            session_id = request.session_id

            # Validate the session
            if get_session(session_id) is None:
                raise HTTPException(
                    status_code=404,
                    detail="Session not found. Create a new session."
                )

        # Retrieve previous conversation
        history = get_conversation_history(session_id)

        jd_context = get_jd_context(session_id)

        # Load professional profile
        profile = get_profile()

        # Build system prompt
        system_prompt = build_system_prompt(profile, jd_context)

        # Generate contextual response
        answer = generate_response(
            system_prompt=system_prompt,
            user_message=request.message,
            conversation_history=history
        )

        # Save messages only after successful generation
        add_message(
            session_id,
            "user",
            request.message
        )

        add_message(
            session_id,
            "assistant",
            answer
        )

        return {
            "session_id": session_id,
            "question": request.message,
            "answer": answer
        }

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=502,
            detail="Unable to generate an AI response. Please try again."
        )
