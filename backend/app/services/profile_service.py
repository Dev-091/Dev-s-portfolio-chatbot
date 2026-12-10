
import json
from pathlib import Path


# Locate backend directory
BASE_DIR = Path(__file__).resolve().parents[2]

# Locate profile.json
PROFILE_PATH = BASE_DIR / "data" / "profile.json"


def get_profile() -> dict:
    """
    Read and return Dev's professional profile.
    """

    try:
        with open(PROFILE_PATH, "r", encoding="utf-8") as file:
            profile_data = json.load(file)

        return profile_data

    except FileNotFoundError:
        raise FileNotFoundError(
            f"Profile file not found: {PROFILE_PATH}"
        )

    except json.JSONDecodeError as error:
        raise ValueError(
            f"Invalid JSON in profile.json: {error}"
        )
