"""ClinicalTrials.gov v2 API search tool."""

import logging
import httpx
from langchain_core.tools import tool

logger = logging.getLogger("app.tools.clinical_trials")

CT_BASE = "https://clinicaltrials.gov/api/v2"


@tool
async def search_clinical_trials(
    condition: str, intervention: str = "", max_results: int = 5
) -> str:
    """Search ClinicalTrials.gov for relevant clinical trials.

    Args:
        condition: Medical condition (e.g., "type 2 diabetes")
        intervention: Optional drug/therapy name
        max_results: Maximum results
    """
    try:
        query_parts = [f"CONDITION:{condition}"]
        if intervention:
            query_parts.append(f"INTERVENTION:{intervention}")

        async with httpx.AsyncClient(timeout=15) as client:
            resp = await client.get(
                f"{CT_BASE}/studies",
                params={
                    "query.cond": condition,
                    "query.intr": intervention or None,
                    "pageSize": max_results,
                    "format": "json",
                    "filter.overallStatus": "RECRUITING",
                },
            )
            data = resp.json()
            studies = data.get("studies", [])

            if not studies:
                return f"No recruiting trials found for: {condition}"

            results = []
            for study in studies:
                proto = study.get("protocolSection", {})
                ident = proto.get("identificationModule", {})
                status = proto.get("statusModule", {})
                nct_id = ident.get("nctId", "N/A")
                title = ident.get("briefTitle", "N/A")
                phase = ", ".join(proto.get("designModule", {}).get("phases", ["N/A"]))
                overall_status = status.get("overallStatus", "N/A")
                results.append(
                    f"- **{title}**\n"
                    f"  NCT: {nct_id} | Phase: {phase} | Status: {overall_status}\n"
                    f"  URL: https://clinicaltrials.gov/study/{nct_id}"
                )

            return f"Clinical trials for '{condition}':\n\n" + "\n\n".join(results)
    except Exception as e:
        logger.error("ClinicalTrials search failed: %s", e)
        return f"Clinical trials search failed: {str(e)}"
