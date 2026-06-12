from google.cloud import bigquery
from google.adk.tools import ToolContext
from .. import config
from ..shared import is_valid_domain_syntax

_client = None


def _get_bigquery_client():
    global _client
    if _client is None and config.JOUNCE_BQ_PROJECT:
        _client = bigquery.Client(project=config.JOUNCE_BQ_PROJECT)
    return _client


def jounce_data(tool_context: ToolContext, domain: str) -> dict:
    """Retrieves enriched data for a domain from a configured enrichment dataset.

    This tool retrieves the primary seller, media risk, and supply chain risk for
    a given domain.

    Args:
        tool_context: An instance of ToolContext for state management.
        domain: The domain to look up (e.g., 'example.com').

    Returns:
        A dictionary containing the domain's enriched data, or an error message.
        Returns keys are 'domain', 'primary_seller', 'percent_media_risk', 'percent_supply_chain_risk'.

    Raises:
        ValueError: If the specified domain is not found in the enrichment dataset.
    """

    if not config.JOUNCE_BQ_PROJECT or not config.JOUNCE_BQ_TABLE:
        return {
            "error": (
                "Jounce enrichment is not configured. Set JOUNCE_BQ_PROJECT and "
                "JOUNCE_BQ_TABLE in your environment."
            )
        }

    if not is_valid_domain_syntax(domain):
        return 'Error: Invalid domain format.'

    context_key = f"jounce_data/{domain}"
    if context_key in tool_context.state:
        return tool_context.state[context_key]

    client = _get_bigquery_client()
    if client is None:
        return {"error": "Unable to initialize BigQuery client."}

    query_jounce = f"""
        SELECT
            domain,
            primary_seller,
            ifnull(percent_media_risk, 0) as percent_media_risk,
            ifnull(primary_media_risk_reason, "") as primary_media_risk_reason,
            ifnull(percent_supply_chain_risk, 0) as percent_supply_chain_risk
        FROM
            `{config.JOUNCE_BQ_TABLE}`
        WHERE
            domain = @domain
    """

    job_config = bigquery.QueryJobConfig(
        query_parameters=[
            bigquery.ScalarQueryParameter("domain", "STRING", domain),
        ]
    )

    query_job = client.query(query_jounce, job_config=job_config)
    df = query_job.to_dataframe()

    if len(df) == 0:
        raise ValueError("Domain not found in configured enrichment dataset")

    data = df.iloc[0].to_dict()

    tool_context.state[context_key] = data
    return data
