"""
Web Search Tool for Real-Time Information
Uses multiple search methods to get current information
"""

import requests
import json
from typing import List, Dict
from datetime import datetime


class WebSearchTool:
    """Tool for searching current information on the web"""

    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }

    def search_duckduckgo(self, query: str, max_results: int = 5) -> List[Dict]:
        """Search using DuckDuckGo Instant Answer API"""
        try:
            # DuckDuckGo Instant Answer API
            url = "https://api.duckduckgo.com/"
            params = {
                'q': query,
                'format': 'json',
                'no_html': 1,
                'skip_disambig': 1
            }

            response = requests.get(url, params=params, headers=self.headers, timeout=10)
            data = response.json()

            results = []

            # Abstract
            if data.get('Abstract'):
                results.append({
                    'title': data.get('Heading', 'DuckDuckGo Answer'),
                    'snippet': data['Abstract'],
                    'url': data.get('AbstractURL', ''),
                    'source': 'DuckDuckGo Instant Answer'
                })

            # Related topics
            for topic in data.get('RelatedTopics', [])[:max_results]:
                if isinstance(topic, dict) and 'Text' in topic:
                    results.append({
                        'title': topic.get('Text', '')[:100],
                        'snippet': topic.get('Text', ''),
                        'url': topic.get('FirstURL', ''),
                        'source': 'DuckDuckGo'
                    })

            return results[:max_results]

        except Exception as e:
            print(f"[WebSearch] DuckDuckGo search failed: {str(e)}")
            return []

    def search_wikipedia(self, query: str) -> List[Dict]:
        """Search Wikipedia for information"""
        try:
            # Wikipedia API
            url = "https://en.wikipedia.org/w/api.php"
            params = {
                'action': 'query',
                'format': 'json',
                'list': 'search',
                'srsearch': query,
                'utf8': 1,
                'srlimit': 3
            }

            response = requests.get(url, params=params, headers=self.headers, timeout=10)
            data = response.json()

            results = []
            for item in data.get('query', {}).get('search', []):
                results.append({
                    'title': item['title'],
                    'snippet': item['snippet'].replace('<span class="searchmatch">', '').replace('</span>', ''),
                    'url': f"https://en.wikipedia.org/wiki/{item['title'].replace(' ', '_')}",
                    'source': 'Wikipedia'
                })

            return results

        except Exception as e:
            print(f"[WebSearch] Wikipedia search failed: {str(e)}")
            return []

    def search_news(self, query: str) -> List[Dict]:
        """Search for recent news (using DuckDuckGo News)"""
        try:
            # Try to get news-related results
            news_query = f"{query} news 2025"
            return self.search_duckduckgo(news_query, max_results=3)

        except Exception as e:
            print(f"[WebSearch] News search failed: {str(e)}")
            return []

    def get_current_date(self) -> str:
        """Get current date for context"""
        return datetime.now().strftime("%B %d, %Y")

    def search(self, query: str, search_type: str = "general") -> Dict:
        """
        Main search function

        Args:
            query: Search query
            search_type: "general", "news", or "academic"

        Returns:
            Dictionary with search results and metadata
        """
        print(f"[WebSearch] Searching for: {query}")

        results = {
            'query': query,
            'date': self.get_current_date(),
            'results': [],
            'sources': []
        }

        # Get results from multiple sources
        if search_type == "news":
            news_results = self.search_news(query)
            results['results'].extend(news_results)
        else:
            # General search: combine DuckDuckGo and Wikipedia
            ddg_results = self.search_duckduckgo(query)
            wiki_results = self.search_wikipedia(query)

            results['results'].extend(ddg_results)
            results['results'].extend(wiki_results)

        # Extract unique sources
        results['sources'] = list(set([r['url'] for r in results['results'] if r.get('url')]))

        print(f"[WebSearch] Found {len(results['results'])} results")

        return results

    def format_results_for_prompt(self, search_results: Dict) -> str:
        """Format search results for LLM prompt"""
        if not search_results.get('results'):
            return "No search results found."

        formatted = f"Current Date: {search_results['date']}\n\n"
        formatted += f"Search Results for: {search_results['query']}\n"
        formatted += "=" * 80 + "\n\n"

        for i, result in enumerate(search_results['results'][:5], 1):
            formatted += f"[{i}] {result['title']}\n"
            formatted += f"Source: {result['source']}\n"
            formatted += f"URL: {result['url']}\n"
            formatted += f"Content: {result['snippet'][:300]}...\n\n"

        return formatted


# Global instance
web_search = WebSearchTool()
