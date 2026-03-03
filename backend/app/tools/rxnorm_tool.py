"""RxNorm drug name lookup tool."""

import logging
import httpx
from langchain_core.tools import tool

logger = logging.getLogger("app.tools.rxnorm")

RXNORM_BASE = "https://rxnav.nlm.nih.gov/REST"


@tool
async def lookup_drug(drug_name: str) -> str:
    """Look up a drug by name in RxNorm to get its RxCUI and related drugs.

    Args:
        drug_name: Name of the drug (brand or generic)
    """
    try:
        async with httpx.AsyncClient(timeout=15) as client:
            resp = await client.get(
                f"{RXNORM_BASE}/drugs.json", params={"name": drug_name}
            )
            data = resp.json()
            groups = data.get("drugGroup", {}).get("conceptGroup", [])

            results = []
            for group in groups:
                concepts = group.get("conceptProperties", [])
                for c in concepts[:5]:
                    results.append(f"- {c['name']} (RxCUI: {c['rxcui']}, Type: {c.get('tty', 'N/A')})")

            if not results:
                return f"No RxNorm data found for: {drug_name}"

            return f"RxNorm results for '{drug_name}':\n" + "\n".join(results)
    except Exception as e:
        logger.error("RxNorm lookup failed: %s", e)
        return f"RxNorm lookup failed: {str(e)}"
