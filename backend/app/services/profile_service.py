
import json
from pathlib import Path

# Locate the backend directory
BASE_DIR = Path(__file__).resolve().parents[2]

# Locate profile.json
PROFILE_PATH = BASE_DIR / "data" / "profile.json"


def get_profile():
    """
    Read and return professional profile data.
    """

    try:
        with open(PROFILE_PATH, "r", encoding="utf-8") as file:
            profile_data = json.load(file)

        return profile_data

    except FileNotFoundError:
        raise FileNotFoundError("Profile JSON file not found.")

    except json.JSONDecodeError:
        raise ValueError("Profile JSON contains invalid syntax.")
