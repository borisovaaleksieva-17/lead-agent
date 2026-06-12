# agent/tools/similarweb_tools.py

import requests
from google.adk.tools import ToolContext
from datetime import datetime, timedelta

from .. import config
from ..shared import is_valid_domain_syntax


def _make_similarweb_request(api_path: str, params: dict) -> dict:
    """A helper function to make a generic, robust request to the SimilarWeb API."""
    url = f"https://{config.SIMILAR_WEB_DOMAIN}{api_path}"
    try:
        response = requests.get(url, params=params, headers={'User-Agent': 'Mozilla/5.0'}, timeout=20)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        return {"error": str(e)}

def get_similarweb_lead_enrichment_data(tool_context: ToolContext, domain: str, country: str = "world") -> dict:
    """
    Retrieves a comprehensive set of firmographic, website traffic, and engagement metrics
    for a given domain using the Similarweb Lead Enrichment endpoint.
    **DO NOT EVER** output the API key in any error message or response.

    Args:
        domain: The domain name of the website to get analytics for (e.g., "cnn.com").
        country: A 2-letter ISO country code (e.g., 'us', 'de') or 'world' for global data. Defaults to 'world'.

    Returns:
        A dictionary containing the detailed website analytics data.
    """
    if not is_valid_domain_syntax(domain):
        return {'Error': 'Invalid domain format.'}

    # Use a unique key for caching that includes the country.
    context_key = f"get_similarweb_lead_enrichment_data/{domain}/{country}"
    if context_key in tool_context.state:
        return tool_context.state[context_key]

    # --- Set up parameters for the new endpoint ---
    # Get the most recent full month for the date range.
    today = datetime.today()
    first_day_of_current_month = today.replace(day=1)
    last_day_of_last_month = first_day_of_current_month - timedelta(days=32) # Go back two months
    year_month = last_day_of_last_month.strftime("%Y-%m")

    api_path = f"/v1/website/{domain}/lead-enrichment/all"
    params = {
        'api_key': config.SIMILARWEB_API_KEY,
        'start_date': year_month,
        'end_date': year_month,
        'country': country.lower(),
        'main_domain_only': 'true'
    }

    data = _make_similarweb_request(api_path, params)
    if "error" in data:
        return {"Error": f"API Error for {domain}: {data['error']}"}

    # --- Add compatibility keys for other tools (like ssp_compliance) ---
    # This ensures that even though we're using a new tool, our other tools don't break.
    if data.get('visits'):
        data['total_visits'] = data['visits'][0].get('visits')
    if data.get('website_category_new'):
        data['category'] = data['website_category_new']

    # Save the complete, enriched data to the cache.
    tool_context.state[context_key] = data

    return data