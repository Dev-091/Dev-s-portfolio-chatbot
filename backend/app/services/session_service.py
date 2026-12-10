
import secrets

# Temporary in-memory session storage
sessions = {}

# Maximum number of previous messages to retain
MAX_HISTORY_MESSAGES = 10


def create_session() -> str:
    """
    Generate a unique session ID and initialize its memory.
    """

    session_id = secrets.token_urlsafe(16)

    sessions[session_id] = {
        "history": [],
        "current_jd": None,
        "jd_analysis": None,
    "matching_result": None
    }

    return session_id


def get_session(session_id: str):
    """
    Retrieve an existing session.
    """

    return sessions.get(session_id)


def get_conversation_history(session_id: str):
    """
    Return conversation history for a session.
    """

    session = get_session(session_id)

    if session is None:
        return None

    return session["history"]


def add_message(session_id: str, role: str, content: str):
    """
    Save a message and limit stored conversation history.
    """

    session = get_session(session_id)

    if session is None:
        raise ValueError("Session does not exist.")

    session["history"].append({
        "role": role,
        "content": content
    })

    # Retain only the latest messages
    session["history"] = session["history"][-MAX_HISTORY_MESSAGES:]


def clear_session(session_id: str):
    """
    Clear conversation history without deleting the session.
    """

    session = get_session(session_id)

    if session is None:
        return False

    session["history"] = []
    session["current_jd"] = None
    session["jd_analysis"] = None
    session["matching_result"] = None

    return True

def save_jd_context(
    session_id: str,
    current_jd: str,
    jd_analysis: dict,
    matching_result: dict
):
    session = get_session(session_id)

    if session is None:
        raise ValueError("Session does not exist.")

    session["current_jd"] = current_jd
    session["jd_analysis"] = jd_analysis
    session["matching_result"] = matching_result


def get_jd_context(session_id: str):
    session = get_session(session_id)

    if session is None:
        return None

    return {
        "current_jd": session["current_jd"],
        "jd_analysis": session["jd_analysis"],
        "matching_result": session["matching_result"]
    }
