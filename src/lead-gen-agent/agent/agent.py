from google.adk.agents import Agent
from .prompts import return_instructions_root

from .tools.similarweb_tools import get_similarweb_lead_enrichment_data
from .tools.deepsee_tools import check_high_risk_signals, check_templated_content_signals
from .tools.prebid_tools import find_prebid_version_tool
from .tools.utility_tools import my_sellers_json_tool
from .tools.compliance_tools import get_ssp_restrictions
from .tools.competitive_intel_tool import get_competitive_intelligence
from .tools.adstxt_tool import analyze_ads_txt
from .tools.email_agent import email_writer_agent
from .tools.search import google_search_grounding
from .tools.jounce_tools import jounce_data
from .tools.research_agent import research_sub_agent
from .tools.internal_data_tool import internal_data_tool
from .tools.sincera_tool import get_sincera_publisher_profile
from .tools.knowledge_base_tool import knowledge_base_tool

# --- Agent Definition ---
root_agent = Agent(
    model='gemini-2.5-flash',
    name='leadGenAgent',
    instruction=return_instructions_root(),
    tools=[
        my_sellers_json_tool,
        get_similarweb_lead_enrichment_data,
        check_high_risk_signals,
        check_templated_content_signals,
        get_ssp_restrictions,
        find_prebid_version_tool,
        get_competitive_intelligence,
        analyze_ads_txt,
        email_writer_agent,
        google_search_grounding,
        jounce_data,
        research_sub_agent,
        internal_data_tool,
        get_sincera_publisher_profile,
        knowledge_base_tool
    ]
)