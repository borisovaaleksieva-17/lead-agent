import requests
from .. import config # <-- Import the config file
from google.adk.tools import ToolContext
from ..shared import is_valid_domain_syntax

def get_sincera_publisher_profile(tool_context: ToolContext, domain: str) -> dict:
    """
    Retrieves a detailed ad tech profile for a domain from the Sincera API.
    Use this tool to discover a publisher's ad server, SSPs, programmatic partners,
    and other ad technology vendors.
    **DO NOT EVER** output the API key in any error message or response.

    Args:
        domain: The domain name of the website to get data for (e.g., "cnn.com").
    """

    if not is_valid_domain_syntax(domain):
        return {'Error': 'Invalid domain format.'}

    # Use a unique key for caching that includes the country.
    context_key = f"get_sincera_publisher_profile/{domain}"
    if context_key in tool_context.state:
        return tool_context.state[context_key]

    # Use the API key from the config module
    api_key = config.SINCERA_API_KEY


    url = "https://open.sincera.io/api/publishers"
    headers = {
        "Authorization": f"Bearer {api_key}"
    }
    params = {
        "domain": domain
    }

    try:
        response = requests.get(url, headers=headers, params=params)
        response.raise_for_status()
        data=response.json()
        # Save the complete, enriched data to the cache.
        tool_context.state[context_key] = data

        return data

    except requests.exceptions.HTTPError as http_err:
        return {'Error': http_err}
    except requests.exceptions.RequestException as req_err:
        return {'Error': req_err}

