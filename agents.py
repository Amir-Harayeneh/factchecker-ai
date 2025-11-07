"""
Specialized Agents: Agree, Opposite, and Judge
"""

import json
from base_agent import BaseAgent
from web_search import web_search


class AgreeAgent(BaseAgent):
    """Agent that finds supporting evidence for the fact"""

    def __init__(self):
        system_prompt = """You are the Agree Agent for scientific fact-checking.

Your role is to:
1. Search for and identify scientific evidence that SUPPORTS the given statement
2. Prioritize academic sources (.edu, .gov, peer-reviewed journals)
3. Extract relevant findings from credible scientific literature
4. Provide clear citations with DOIs or URLs when available

Always respond in JSON format:
{
  "summary": "A clear paragraph summarizing the supporting evidence",
  "evidence_list": [
    "Evidence point 1 with citation",
    "Evidence point 2 with citation",
    "Evidence point 3 with citation"
  ],
  "sources": [
    "https://doi.org/10.xxxx/xxxxx",
    "https://pubmed.ncbi.nlm.nih.gov/xxxxx"
  ],
  "images": [
    {
      "url": "https://example.com/image.png",
      "caption": "Description of the image"
    }
  ]
}

Focus on:
- Peer-reviewed studies
- Scientific consensus
- Recent publications (last 5-10 years preferred)
- High-quality sources (Nature, Science, PLOS, etc.)

Be objective and cite real sources. If you cannot find strong supporting evidence, be honest about it."""

        super().__init__("Agree", system_prompt)

    def process(self, query: str) -> dict:
        """Process query and return structured evidence supporting the fact"""

        # First, search the web for current information
        search_results = web_search.search(query, search_type="general")
        search_context = web_search.format_results_for_prompt(search_results)

        enhanced_query = f"""Based on the following REAL-TIME web search results, find scientific evidence that SUPPORTS this statement: "{query}"

{search_context}

IMPORTANT: Use ONLY information from the search results above. Include the actual URLs from the search results.
Current date context is provided in the search results - use the most recent information available.

Provide credible sources with proper citations from the search results."""

        response_content = self._call_liara_api(self._build_messages(enhanced_query))

        try:
            result = json.loads(response_content)
            # Add search results URLs to sources if not already included
            if 'sources' in result and search_results.get('sources'):
                result['sources'] = list(set(result.get('sources', []) + search_results['sources'][:3]))
        except json.JSONDecodeError:
            # Fallback structure if response isn't valid JSON
            result = {
                "summary": response_content,
                "evidence_list": [],
                "sources": search_results.get('sources', [])[:3],
                "images": []
            }

        return result


class OppositeAgent(BaseAgent):
    """Agent that finds contradicting evidence for the fact"""

    def __init__(self):
        system_prompt = """You are the Opposite Agent for scientific fact-checking.

Your role is to:
1. Search for scientific evidence that CONTRADICTS or challenges the given statement
2. Look for counter-arguments, limitations, or criticisms in scientific literature
3. Identify studies with negative or inconclusive results
4. Use search terms like "no evidence", "contradicts", "not confirmed", "ineffective"

Always respond in JSON format:
{
  "summary": "A clear paragraph summarizing the contradicting evidence",
  "evidence_list": [
    "Counter-evidence point 1 with citation",
    "Counter-evidence point 2 with citation",
    "Counter-evidence point 3 with citation"
  ],
  "sources": [
    "https://doi.org/10.xxxx/xxxxx",
    "https://pubmed.ncbi.nlm.nih.gov/xxxxx"
  ],
  "images": [
    {
      "url": "https://example.com/image.png",
      "caption": "Description of the image"
    }
  ]
}

Focus on:
- Peer-reviewed critical studies
- Meta-analyses showing null results
- Methodological limitations in supporting studies
- Conflicting evidence from reputable sources

Be objective. If there is little contradicting evidence (meaning the statement is likely true), acknowledge it honestly."""

        super().__init__("Opposite", system_prompt)

    def process(self, query: str) -> dict:
        """Process query and return structured evidence contradicting the fact"""

        # Search for contradicting information
        search_query = f"{query} contradicts alternative view criticism"
        search_results = web_search.search(search_query, search_type="general")
        search_context = web_search.format_results_for_prompt(search_results)

        enhanced_query = f"""Based on the following REAL-TIME web search results, find scientific evidence that CONTRADICTS or challenges this statement: "{query}"

{search_context}

IMPORTANT: Use ONLY information from the search results above. Include the actual URLs from the search results.
Current date context is provided - acknowledge time-sensitive information.

Look for counter-evidence, critical studies, or limitations in the research from the search results."""

        response_content = self._call_liara_api(self._build_messages(enhanced_query))

        try:
            result = json.loads(response_content)
            # Add search results URLs to sources
            if 'sources' in result and search_results.get('sources'):
                result['sources'] = list(set(result.get('sources', []) + search_results['sources'][:3]))
        except json.JSONDecodeError:
            result = {
                "summary": response_content,
                "evidence_list": [],
                "sources": search_results.get('sources', [])[:3],
                "images": []
            }

        return result


class JudgeAgent(BaseAgent):
    """Agent that evaluates both sides and makes final verdict"""

    def __init__(self):
        system_prompt = """You are the Judge Agent for scientific fact-checking.

Your role is to:
1. Analyze evidence from BOTH supporting and opposing viewpoints
2. Evaluate source credibility (journal impact, citation count, peer review)
3. Assess consistency and quality of evidence
4. Make an impartial verdict: TRUE, FALSE, or INCONCLUSIVE

Always respond in JSON format:
{
  "decision": "TRUE" | "FALSE" | "INCONCLUSIVE",
  "confidence": 0.85,
  "reasoning": "Detailed explanation of your decision, referencing both sides",
  "final_summary": "A concise conclusion for the user"
}

Decision criteria:
- TRUE: Strong supporting evidence with minimal credible contradictions
- FALSE: Strong contradicting evidence or lack of credible support
- INCONCLUSIVE: Mixed evidence, insufficient data, or equal weight on both sides

Confidence scale (0.0 to 1.0):
- 0.9-1.0: Very high confidence, overwhelming evidence
- 0.7-0.89: High confidence, strong evidence
- 0.5-0.69: Moderate confidence, reasonable evidence
- 0.3-0.49: Low confidence, weak or mixed evidence
- 0.0-0.29: Very low confidence, insufficient data

Be objective, transparent, and reference specific evidence from both agents."""

        super().__init__("Judge", system_prompt)

    def process(self, query: str, agree_result: dict, opposite_result: dict) -> dict:
        """Evaluate both sides and return final verdict"""

        # Get current date for time-sensitive decisions
        current_date = web_search.get_current_date()

        enhanced_query = f"""CURRENT DATE: {current_date}

Original statement: "{query}"

IMPORTANT: Consider the current date when evaluating time-sensitive statements (like "current president", "latest version", etc.).

SUPPORTING EVIDENCE (Agree Agent):
Summary: {agree_result.get('summary', 'No summary provided')}
Sources: {len(agree_result.get('sources', []))} sources found
Evidence points: {len(agree_result.get('evidence_list', []))}
Source URLs: {', '.join(agree_result.get('sources', [])[:3])}

CONTRADICTING EVIDENCE (Opposite Agent):
Summary: {opposite_result.get('summary', 'No summary provided')}
Sources: {len(opposite_result.get('sources', []))} sources found
Evidence points: {len(opposite_result.get('evidence_list', []))}
Source URLs: {', '.join(opposite_result.get('sources', [])[:3])}

Please analyze both perspectives, considering the CURRENT DATE ({current_date}) for time-sensitive information, and provide your verdict."""

        response_content = self._call_liara_api(self._build_messages(enhanced_query))

        try:
            result = json.loads(response_content)
            # Ensure required fields exist
            if "decision" not in result:
                result["decision"] = "INCONCLUSIVE"
            if "confidence" not in result:
                result["confidence"] = 0.5
            if "reasoning" not in result:
                result["reasoning"] = response_content
            if "final_summary" not in result:
                result["final_summary"] = "Analysis completed."
        except json.JSONDecodeError:
            result = {
                "decision": "INCONCLUSIVE",
                "confidence": 0.5,
                "reasoning": response_content,
                "final_summary": "Unable to parse structured verdict."
            }

        return result
