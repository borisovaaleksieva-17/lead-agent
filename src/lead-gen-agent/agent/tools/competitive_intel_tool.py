from .. import config

def get_competitive_intelligence(competitor_name: str) -> dict:
    """
    Retrieves approved positioning points against a given competitor.
    Use this to get talking points for a competitive email.
    """
    for key, value in config.COMPETITIVE_INFO.items():
        if key.lower() == competitor_name.lower():
            return value

    return {
        "error": f"No competitive intelligence found for '{competitor_name}'. Please choose from: {list(config.COMPETITIVE_INFO.keys())}"
    }
