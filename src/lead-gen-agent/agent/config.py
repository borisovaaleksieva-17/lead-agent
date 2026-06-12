# lead-gen-agent/agent/config.py

import os
from google.cloud import secretmanager

def get_secret(project_id, secret_name):
    """Access the latest version of the given secret."""
    if not project_id:
        return None
    try:
        client = secretmanager.SecretManagerServiceClient()
        name = f"projects/{project_id}/secrets/{secret_name}/versions/latest"
        response = client.access_secret_version(request={"name": name})
        return response.payload.data.decode("UTF-8")
    except Exception as e:
        print(f"Error retrieving secret '{secret_name}': {e}", file=os.sys.stderr)
        return None

# API keys
SIMILARWEB_API_KEY = os.getenv('SIMILARWEB_API_KEY')
DEEPSEE_API_KEY = os.getenv('DEEPSEE_API_KEY')
project_id = os.getenv('GOOGLE_CLOUD_PROJECT', '')

if not SIMILARWEB_API_KEY and project_id:
    SIMILARWEB_API_KEY = get_secret(project_id, 'similarweb-api-key')

if not DEEPSEE_API_KEY and project_id:
    DEEPSEE_API_KEY = get_secret(project_id, 'deepsee-api-key')

SINCERA_API_KEY = os.getenv('SINCERA_API_KEY')

if not SINCERA_API_KEY and project_id:
    SINCERA_API_KEY = get_secret(project_id, 'sincera-api-key')

RAG_CORPUS = os.getenv('RAG_CORPUS')

JOUNCE_BQ_PROJECT = os.getenv('JOUNCE_BQ_PROJECT', '')
JOUNCE_BQ_TABLE = os.getenv('JOUNCE_BQ_TABLE', '')

# Defines constants used in API calls
SIMILARWEB_END_DATE = '2025-04'
PREBID_RELEASES_URL = "https://api.github.com/repos/prebid/Prebid.js/releases"
DEEPSEE_DOMAIN = "api.portal.deepsee.io"
SIMILAR_WEB_DOMAIN = "api.similarweb.com"

# The requirements for each SSP that the compliance check tool will use.
SSP_REQUIREMENTS = {
    "AcuityAds / Illumin": {"min_monthly_visits": 3000000, "primary_geos": ["US", "CA", "EU", "LATAM"], "restricted_content": []},
    "Cadent.tv": {"min_monthly_visits": None, "primary_geos": ["US", "CA"], "restricted_content": []},
    "Concert": {"min_monthly_visits": 5000000, "primary_geos": ["US", "EU"], "restricted_content": []},
    "Criteo": {"min_monthly_visits": None, "primary_geos": [], "restricted_content": ["Gambling", "Alcohol", "Tobacco"]},
    "Equativ": {"min_monthly_visits": 50000, "primary_geos": [], "restricted_content": []},
    "GumGum": {"min_monthly_visits": 100000, "primary_geos": ["US", "CA", "EU", "AU"], "restricted_content": ["Tobacco", "Weapons", "Astrology", "Consumer Loans", "Politics", "Religion", "Gambling", "Video Games", "Weight Loss"]},
    "Index Exchange": {"min_monthly_visits": 5000, "primary_geos": [], "restricted_content": ["Copyright", "Fake News/Biased News Content"]},
    "InMobi": {"min_monthly_visits": 300000, "primary_geos": [], "restricted_content": ["Weapons", "Gambling", "Alcohol", "Political", "Dating", "Sensitive Social Issues"]},
    "Insticator Magnite": {"min_monthly_visits": 1000000, "primary_geos": [], "restricted_content": ["Copyright", "Weapons", "Politics"]},
    "Minute Media": {"min_monthly_visits": 100000, "primary_geos": ["US", "CA", "EU"], "restricted_content": []},
    "Nativo": {"min_monthly_visits": 2000000, "primary_geos": ["US", "CA", "EU"], "restricted_content": ["Weapons", "Gambling", "Politics"]},
    "One Taq": {"min_monthly_visits": None, "primary_geos": ["US", "CA", "EU", "LATAM"], "restricted_content": []},
    "OpenX": {"min_monthly_visits": None, "primary_geos": [], "restricted_content": ["Weapons", "Gambling", "Alcohol", "Tobacco"]},
    "PubMatic": {"min_monthly_visits": None, "primary_geos": ["US", "CA", "EU", "LATAM"], "restricted_content": ["Weapons", "Tobacco", "Gambling", "Sensitive Social Issues", "MFA"]},
    "Pulsepoint": {"min_monthly_visits": None, "primary_geos": ["US", "CA", "EU", "LATAM", "Other"], "restricted_content": ["Weapons", "Alcohol"]},
    "Rise": {"min_monthly_visits": 150000, "primary_geos": ["US", "CA", "EU"], "restricted_content": ["Weapons", "Copyright", "Tobacco"]},
    "Sharethrough": {"min_monthly_visits": None, "primary_geos": ["US", "CA", "EU"], "restricted_content": ["Weapons", "Copyright", "Tobacco", "Politics", "Gambling", "MFA"]},
    "Sonobi": {"min_monthly_visits": None, "primary_geos": ["US", "CA"], "restricted_content": ["Weapons", "Gambling"]},
    "Sovrn": {"min_monthly_visits": None, "primary_geos": [], "restricted_content": []},
    "Teads": {"min_monthly_visits": 500000, "primary_geos": [], "restricted_content": []},
    "Triplelift": {"min_monthly_visits": None, "primary_geos": [], "restricted_content": ["Gambling", "Alcohol", "Sensitive Social Issues"]},
    "The Trade Desk": {"min_monthly_visits": None, "primary_geos": [], "restricted_content": ["Weapons", "Tobacco", "Alcohol", "Sensitive Social Issues", "MFA"]},
    "Undertone": {"min_monthly_visits": None, "primary_geos": ["US", "CA"], "restricted_content": ["Weapons"]},
    "Verve Group": {"min_monthly_visits": None, "primary_geos": [], "restricted_content": []},
    "Xandr/Microsoft": {"min_monthly_visits": None, "primary_geos": [], "restricted_content": ["Weapons"]},
    "Yieldmo": {"min_monthly_visits": None, "primary_geos": ["US", "CA", "EU", "AU"], "restricted_content": ["Copyright", "Weapons"]},
}

# Maps a website's general category to a specific SSP content restriction.
CATEGORY_TO_RESTRICTION_MAP = {
    "news and media": ["politics", "fake news/biased news content"],
    "faith and beliefs": ["religion"],
    "adult": ["adult", "sensitive social issues"],
    "gambling": ["gambling"],
    "sports/sports": ["gambling"],
    "games/video games and consoles": ["video games"]
}

# Example competitive intelligence template. Replace with your own approved messaging.
COMPETITIVE_INFO = {
    "AdSense": {
        "weakness": "Single-source demand with limited header bidding features.",
        "company_wins": [
            "Header bidding can increase competition across multiple demand sources.",
            "Additional demand partners may improve fill and CPM performance.",
        ],
    },
    "Ezoic": {
        "weakness": "May rely on reseller demand and less transparent deal structures.",
        "company_wins": [
            "Direct demand relationships can reduce intermediary fees.",
            "Managed optimization may simplify ongoing ad stack maintenance.",
        ],
    },
    "Mediavine": {
        "company_wins": [
            "More flexible ad placement options for custom site layouts.",
            "Stronger support for modern site architectures such as SPAs.",
        ],
    },
}
