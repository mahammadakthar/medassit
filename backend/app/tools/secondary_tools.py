"""Secondary medical API tools — CDC, MedlinePlus, WHO ICD-11, OpenFoodFacts."""

import logging
import httpx
from langchain_core.tools import tool

logger = logging.getLogger("app.tools.secondary")


@tool
async def search_medlineplus(query: str) -> str:
    """Search MedlinePlus for consumer-friendly health information.

    Args:
        query: Health topic to search (e.g., "high blood pressure")
    """
    try:
        async with httpx.AsyncClient(timeout=15) as client:
            resp = await client.get(
                "https://wsearch.nlm.nih.gov/ws/query",
                params={"db": "healthTopics", "term": query, "retmax": 5},
            )
            # Parse XML response
            text = resp.text
            # Simple extraction — look for titles and URLs
            import re
            titles = re.findall(r'<content name="title">(.*?)</content>', text)
            urls = re.findall(r'<content name="FullSummary">(.*?)</content>', text, re.DOTALL)

            if not titles:
                return f"No MedlinePlus results for: {query}"

            results = [f"- {title}" for title in titles[:5]]
            return f"MedlinePlus topics for '{query}':\n" + "\n".join(results)
    except Exception as e:
        logger.error("MedlinePlus search failed: %s", e)
        return f"MedlinePlus search failed: {str(e)}"


@tool
async def search_icd11(query: str) -> str:
    """Search WHO ICD-11 classification for disease coding.

    Args:
        query: Disease or condition name (e.g., "diabetes mellitus type 2")
    """
    try:
        async with httpx.AsyncClient(timeout=15) as client:
            resp = await client.get(
                "https://id.who.int/icd/release/11/2024-01/mms/search",
                params={"q": query, "subtreesFilter": "", "flatResults": "true"},
                headers={"Accept": "application/json", "API-Version": "v2", "Accept-Language": "en"},
            )
            if resp.status_code != 200:
                return f"ICD-11 search returned status {resp.status_code} for: {query}"

            data = resp.json()
            entities = data.get("destinationEntities", [])
            if not entities:
                return f"No ICD-11 results for: {query}"

            results = []
            for e in entities[:5]:
                title = e.get("title", "N/A")
                code = e.get("theCode", "N/A")
                results.append(f"- {title} (Code: {code})")

            return f"ICD-11 results for '{query}':\n" + "\n".join(results)
    except Exception as e:
        logger.error("ICD-11 search failed: %s", e)
        return f"ICD-11 search failed: {str(e)}"


@tool
async def search_food_facts(food_name: str) -> str:
    """Search OpenFoodFacts for nutritional information.

    Args:
        food_name: Food product name
    """
    try:
        async with httpx.AsyncClient(timeout=15) as client:
            resp = await client.get(
                "https://world.openfoodfacts.org/cgi/search.pl",
                params={"search_terms": food_name, "json": 1, "page_size": 3},
            )
            data = resp.json()
            products = data.get("products", [])
            if not products:
                return f"No food data found for: {food_name}"

            results = []
            for p in products[:3]:
                name = p.get("product_name", "Unknown")
                nutri = p.get("nutriscore_grade", "N/A")
                energy = p.get("nutriments", {}).get("energy-kcal_100g", "N/A")
                results.append(f"- {name} (Nutri-Score: {nutri}, Energy: {energy} kcal/100g)")

            return f"Food data for '{food_name}':\n" + "\n".join(results)
    except Exception as e:
        logger.error("OpenFoodFacts search failed: %s", e)
        return f"Food search failed: {str(e)}"
