"""PubMed E-Utilities search tool."""

import logging
import httpx
from langchain_core.tools import tool

logger = logging.getLogger("app.tools.pubmed")

PUBMED_BASE = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"


@tool
async def search_pubmed(query: str, max_results: int = 5) -> str:
    """Search PubMed for medical literature. Returns article titles, abstracts, and PMIDs.

    Args:
        query: Medical search query (e.g., "metformin type 2 diabetes efficacy")
        max_results: Maximum number of results (default 5)
    """
    try:
        async with httpx.AsyncClient(timeout=15) as client:
            # Step 1: Search for PMIDs
            search_resp = await client.get(
                f"{PUBMED_BASE}/esearch.fcgi",
                params={"db": "pubmed", "term": query, "retmax": max_results, "retmode": "json"},
            )
            search_data = search_resp.json()
            pmids = search_data.get("esearchresult", {}).get("idlist", [])

            if not pmids:
                return f"No PubMed results found for: {query}"

            # Step 2: Fetch summaries
            summary_resp = await client.get(
                f"{PUBMED_BASE}/esummary.fcgi",
                params={"db": "pubmed", "id": ",".join(pmids), "retmode": "json"},
            )
            summary_data = summary_resp.json()

            results = []
            for pmid in pmids:
                article = summary_data.get("result", {}).get(pmid, {})
                title = article.get("title", "N/A")
                source = article.get("source", "N/A")
                pubdate = article.get("pubdate", "N/A")
                results.append(
                    f"- **{title}** ({source}, {pubdate}) [PMID: {pmid}]"
                    f"\n  URL: https://pubmed.ncbi.nlm.nih.gov/{pmid}/"
                )

            return f"PubMed results for '{query}':\n\n" + "\n\n".join(results)
    except Exception as e:
        logger.error("PubMed search failed: %s", e)
        return f"PubMed search failed: {str(e)}"
