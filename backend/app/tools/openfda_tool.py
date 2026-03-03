"""OpenFDA drug search tool."""

import logging
import httpx
from langchain_core.tools import tool

logger = logging.getLogger("app.tools.openfda")

OPENFDA_BASE = "https://api.fda.gov"


@tool
async def search_drug_labels(drug_name: str, max_results: int = 3) -> str:
    """Search OpenFDA for drug labeling, adverse events, and safety information.

    Args:
        drug_name: Name of the drug (e.g., "lisinopril")
        max_results: Maximum results to return
    """
    try:
        async with httpx.AsyncClient(timeout=15) as client:
            resp = await client.get(
                f"{OPENFDA_BASE}/drug/label.json",
                params={"search": f'openfda.brand_name:"{drug_name}"', "limit": max_results},
            )
            if resp.status_code == 404:
                return f"No FDA label data found for: {drug_name}"

            data = resp.json()
            results_list = data.get("results", [])
            if not results_list:
                return f"No FDA label data found for: {drug_name}"

            output = []
            for r in results_list:
                brand = r.get("openfda", {}).get("brand_name", ["Unknown"])[0]
                generic = r.get("openfda", {}).get("generic_name", ["Unknown"])[0]
                warnings = (r.get("warnings", [""]) or [""])[0][:500]
                interactions = (r.get("drug_interactions", [""]) or [""])[0][:500]
                output.append(
                    f"**{brand}** (Generic: {generic})\n"
                    f"  Warnings: {warnings}\n"
                    f"  Interactions: {interactions}"
                )

            return f"FDA Label Info for '{drug_name}':\n\n" + "\n\n".join(output)
    except Exception as e:
        logger.error("OpenFDA search failed: %s", e)
        return f"OpenFDA search failed: {str(e)}"


@tool
async def search_adverse_events(drug_name: str, max_results: int = 5) -> str:
    """Search OpenFDA for drug adverse event reports.

    Args:
        drug_name: Name of the drug
        max_results: Maximum results to return
    """
    try:
        async with httpx.AsyncClient(timeout=15) as client:
            resp = await client.get(
                f"{OPENFDA_BASE}/drug/event.json",
                params={
                    "search": f'patient.drug.medicinalproduct:"{drug_name}"',
                    "count": "patient.reaction.reactionmeddrapt.exact",
                    "limit": max_results,
                },
            )
            if resp.status_code == 404:
                return f"No adverse event data for: {drug_name}"

            data = resp.json()
            results_list = data.get("results", [])
            if not results_list:
                return f"No adverse event data for: {drug_name}"

            reactions = [f"- {r['term']} ({r['count']} reports)" for r in results_list]
            return f"Top adverse events for '{drug_name}':\n" + "\n".join(reactions)
    except Exception as e:
        logger.error("OpenFDA adverse events failed: %s", e)
        return f"Adverse event search failed: {str(e)}"
