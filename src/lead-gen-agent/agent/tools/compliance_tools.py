import logging
from .. import config

logger = logging.getLogger(__name__)

def get_ssp_restrictions() -> dict:
    """
    Returns the pre-defined SSP restrictions and requirements.
    This is used to check if a domain meets the SSP compliance criteria.
    """
    return config.SSP_REQUIREMENTS, config.CATEGORY_TO_RESTRICTION_MAP