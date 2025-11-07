"""
Base Agent Class with Liara API Integration
"""

import os
import requests
import json
from typing import Dict, List, Optional
from dotenv import load_dotenv
from storage import storage

# Load environment variables
load_dotenv()


class BaseAgent:
    """Base class for all FactChecker agents"""

    def __init__(self, name: str, system_prompt: str):
        self.name = name
        self.system_prompt = system_prompt
        self.api_base_url = os.getenv("LIARA_API_BASE_URL")
        self.model_id = os.getenv("LIARA_MODEL_ID")
        self.api_key = os.getenv("LIARA_API_KEY")
        self.storage = storage

        # Validate configuration
        if not all([self.api_base_url, self.model_id, self.api_key]):
            raise ValueError("Missing required environment variables for Liara API")

    def _build_messages(self, user_query: str) -> List[Dict[str, str]]:
        """Build message list with memory context"""
        messages = [{"role": "system", "content": self.system_prompt}]

        # Add memory context (last 5 messages)
        memory = self.storage.get_agent_memory(self.name)
        for mem in memory:
            messages.append({"role": "assistant", "content": mem})

        # Add current query
        messages.append({"role": "user", "content": user_query})

        return messages

    def _call_liara_api(self, messages: List[Dict[str, str]]) -> str:
        """Make API call to Liara GPT-4o-mini"""
        url = f"{self.api_base_url}/chat/completions"
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

        payload = {
            "model": self.model_id,
            "messages": messages,
            "temperature": 0.7,
            "max_tokens": 1500
        }

        try:
            response = requests.post(url, headers=headers, json=payload, timeout=30)
            response.raise_for_status()

            data = response.json()
            content = data["choices"][0]["message"]["content"]

            # Save to memory
            self.storage.add_agent_memory(self.name, content)

            return content

        except requests.exceptions.RequestException as e:
            error_msg = f"API call failed: {str(e)}"
            print(f"[{self.name}] {error_msg}")
            raise

    def process(self, query: str) -> Dict:
        """Process query and return structured result"""
        messages = self._build_messages(query)
        response = self._call_liara_api(messages)

        try:
            # Try to parse as JSON
            result = json.loads(response)
        except json.JSONDecodeError:
            # If not JSON, wrap in structure
            result = {
                "summary": response,
                "sources": [],
                "evidence_list": []
            }

        return result

    def get_memory(self) -> List[str]:
        """Get agent's memory"""
        return self.storage.get_agent_memory(self.name)

    def clear_memory(self):
        """Clear agent's memory"""
        self.storage.clear_agent_memory(self.name)
