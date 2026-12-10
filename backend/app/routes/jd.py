from fastapi import APIRouter, HTTPException

from app.schemas.jd import JDRequest
from app.services.jd_service import analyze_job_description
from app.services.profile_service import get_profile
from app.services.matching_service import match_job_description
from app.services.session_service import (
    create_session,
    get_session,
    save_jd_context
)

router = APIRouter(
    prefix="/jd",
    tags=["Job Description Analyzer"]
)


@router.post("/match")
def match_jd(request: JDRequest):

    try:
        # Step 1: Get or create recruiter session
        if request.session_id is None:
            session_id = create_session()
        else:
            session_id = request.session_id

            if get_session(session_id) is None:
                raise HTTPException(
                    status_code=404,
                    detail="Invalid session ID."
                )

        # Step 2: Extract JD requirements
        jd_analysis = analyze_job_description(
            request.job_description
        )

        # Step 3: Load candidate profile
        profile = get_profile()

        # Step 4: Perform LLM matching
        matching_result = match_job_description(
            profile=profile,
            jd_analysis=jd_analysis.model_dump()
        )

        # Step 5: Save JD context in session
        save_jd_context(
            session_id=session_id,
            current_jd=request.job_description,
            jd_analysis=jd_analysis.model_dump(),
            matching_result=matching_result.model_dump()
        )

        return {
            "status": "success",
            "session_id": session_id,
            "message": "JD matching completed successfully.",
            "jd_analysis": jd_analysis.model_dump(),
            "matching_result": matching_result.model_dump()
        }

    except HTTPException:
        raise

    except ValueError as error:
        raise HTTPException(
            status_code=422,
            detail=str(error)
        )

    except Exception:
        raise HTTPException(
            status_code=502,
            detail="Unable to complete JD matching. Please try again."
        )@router.post("/match")
def match_jd(request: JDRequest):

    try:
        # Step 1: Get or create recruiter session
        if request.session_id is None:
            session_id = create_session()
        else:
            session_id = request.session_id

            if get_session(session_id) is None:
                raise HTTPException(
                    status_code=404,
                    detail="Invalid session ID."
                )

        # Step 2: Extract JD requirements
        jd_analysis = analyze_job_description(
            request.job_description
        )

        # Step 3: Load candidate profile
        profile = get_profile()

        # Step 4: Perform LLM matching
        matching_result = match_job_description(
            profile=profile,
            jd_analysis=jd_analysis.model_dump()
        )

        # Step 5: Save JD context in session
        save_jd_context(
            session_id=session_id,
            current_jd=request.job_description,
            jd_analysis=jd_analysis.model_dump(),
            matching_result=matching_result.model_dump()
        )

        return {
            "status": "success",
            "session_id": session_id,
            "message": "JD matching completed successfully.",
            "jd_analysis": jd_analysis.model_dump(),
            "matching_result": matching_result.model_dump()
        }

    except HTTPException:
        raise

    except ValueError as error:
        raise HTTPException(
            status_code=422,
            detail=str(error)
        )

    except Exception:
        raise HTTPException(
            status_code=502,
            detail="Unable to complete JD matching. Please try again."
        )