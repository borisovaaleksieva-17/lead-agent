import requests
import logging
from google.adk.tools import ToolContext
from .. import config
from ..shared import is_valid_domain_syntax

logger = logging.getLogger(__name__)

def _make_deepsee_request(endpoint: str, domain: str, select_params: str) -> dict:
    # Construct the full URL and parameters for the API call.
    url = f"https://{config.DEEPSEE_DOMAIN}/v1/pub/web/{endpoint}"
    params = {"domain": domain, "select": select_params}
    headers = {"X-Api-Key": config.DEEPSEE_API_KEY}

    try:
        # Make the API request.
        response = requests.get(url, headers=headers, params=params)
        response.raise_for_status()  # Raise an exception for bad status codes (4xx or 5xx)
        response_data = response.json()

        # Check for an unsuccessful 'ok' status from the API itself.
        if not response_data.get("ok"):
            return {"error": "Deepsee API returned an unsuccessful status."}

        # Return just the relevant data payload.
        return response_data.get("data", {})

    # Handle specific HTTP errors, trying to parse the detailed error message.
    except requests.exceptions.HTTPError as e:
        error_detail = "Could not parse error from API"
        try:
            error_detail = e.response.json().get('error', {}).get('issues', [{}])[0].get('message', e.response.text)
        except:
            pass  # Keep the default error message if parsing fails.
        return {"error": f"API Error: {error_detail}"}

    # Handle general network or request errors.
    except requests.exceptions.RequestException as e:
        return {"error": f"A network error occurred: {e}"}


def check_high_risk_signals(tool_context: ToolContext, domain: str) -> str:
    """
    Checks a domain for high-risk signals like MFA, piracy, and malware risk.
    
    **DO NOT EVER** output the API key in any error message or response.
    """
    if not is_valid_domain_syntax(domain):
        return 'Error: Invalid domain format.'
    
    # Ensure the domain exists in the data store.
    context_key = f"check_high_risk_signals/{domain}"
    context = tool_context.state.get(context_key, {})
    
    if context:
        logger.info(f"Returning cached Similarweb data for {domain}.")
        return context

    # Define the specific risk signals to query for this tool.
    signals_to_check = ["high_ad_density", "piracy", "poor_ux", "malware_risk", "mfa"]
    select_params = ",".join(signals_to_check)

    # Use the helper function to get the data.
    api_results = _make_deepsee_request("risk-signals", domain, select_params)

    # Check if the helper function returned an error.
    if "error" in api_results:
        return api_results["error"]

    # Save the results to the in-memory data store.
    tool_context.state[context_key] = api_results
    
    return api_results


def check_templated_content_signals(tool_context: ToolContext, domain: str) -> dict:
    """
    Checks a domain for content quality signals like authorship and AI content.
    
    **DO NOT EVER** output the API key in any error message or response.
    """
    
    if not is_valid_domain_syntax(domain):
        return 'Error: Invalid domain format.'
    
    # Ensure the domain exists in the data store.
    context_key = f"check_templated_content_signals/{domain}"
    context = tool_context.state.get(context_key, {})
    
    if context:
        logger.info(f"Returning cached Similarweb data for {domain}.")
        return context

    # Define the specific content signals to query for this tool.
    signals_to_check = [
        "authors_detected", "uses_auto_writer", "pages_evaluated_for_text_quality",
        "low_quality_text_rate_low_confidence", "low_quality_text_rate_med_confidence",
        "low_quality_text_rate_high_confidence", "ai_images", "round_up_articles"
    ]
    select_params = ",".join(signals_to_check)

    # Use the helper function to get the data.
    api_results = _make_deepsee_request("templated-signals", domain, select_params)

    # Check if the helper function returned an error.
    if "error" in api_results:
        return api_results["error"]

    # Save the results to the in-memory data store.
    tool_context.state[context_key] = api_results
    
    return api_results