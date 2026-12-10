
from fastapi import APIRouter, HTTPException

from app.services.profile_service import get_profile

router = APIRouter(
    prefix="/profile",
    tags=["Profile"]
)


@router.get("/")
def read_profile():

    try:
        profile = get_profile()
        return profile

    except FileNotFoundError as error:
        raise HTTPException(status_code=500, detail=str(error))

    except ValueError as error:
        raise HTTPException(status_code=500, detail=str(error))
