import requests

from config import TRUSTED_DOMAINS
from services.serper_service import search_serper
from services.huggingface_service import analyze_text_with_mistral

print("===== VERIFIER.PY LOADED =====")
print(__file__)


def extract_content(url):
    try:
        response = requests.get(
            url,
            timeout=10,
            headers={
                "User-Agent": "Mozilla/5.0"
            }
        )

        response.raise_for_status()

        return response.text[:2000]

    except Exception as e:
        print(f"Extraction Error ({url}):", e)
        return ""


def compose_prompt(claim, reference_texts):

    prompt = f"""
You are a professional fact-checking assistant.

Analyze the following claim ONLY using the reference sources below.

Claim:
{claim}

Reference Sources:
"""

    if reference_texts:
        for i, (title, content) in enumerate(reference_texts, start=1):
            prompt += f"""

SOURCE {i}
TITLE: {title}

CONTENT:
{content[:500]}
"""
    else:
        prompt += """

No reference source content could be extracted.
Use your general knowledge to answer carefully.
"""

    prompt += """

Return ONLY valid JSON.

{
  "assessment":"true",
  "reliability_score":95,
  "reasoning":"Explain briefly."
}

Do not return markdown.
Do not use ```json.
Do not write anything except JSON.
"""

    return prompt


async def fact_check(claim):

    search_results = search_serper(claim)

    trusted_results = [
        r for r in search_results
        if any(domain in r.get("link", "") for domain in TRUSTED_DOMAINS)
    ]

    reference_texts = []
    source_links = []

    for result in trusted_results[:5]:

        url = result.get("link")
        title = result.get("title", url)

        if not url:
            continue

        # Always return the link to the frontend
        source_links.append(url)

        # Try to extract page content
        content = extract_content(url)

        if content:
            reference_texts.append((title, content))

    prompt = compose_prompt(claim, reference_texts)

    analysis = await analyze_text_with_mistral(prompt)

    return {
        "assessment": analysis.get("assessment", "unverifiable"),
        "reliability_score": analysis.get("reliability_score", 0),
        "reasoning": analysis.get(
            "reasoning",
            "No reasoning provided."
        ),
        "sources": source_links
    }