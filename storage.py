"""
JSON Storage System for FactChecker
Handles persistent storage of facts and agent memory
"""

import json
import os
from datetime import datetime
from typing import Dict, List, Any, Optional
from pathlib import Path


class StorageManager:
    """Manages local JSON storage for facts and memory"""

    def __init__(self, fact_storage_path: str = "fact_storage.json",
                 memory_storage_path: str = "memory/fact_history.json"):
        self.fact_storage_path = fact_storage_path
        self.memory_storage_path = memory_storage_path
        self._initialize_storage()

    def _initialize_storage(self):
        """Initialize storage files if they don't exist"""
        # Initialize fact storage
        if not os.path.exists(self.fact_storage_path):
            self._write_json(self.fact_storage_path, {"facts": []})

        # Ensure memory directory exists
        memory_dir = os.path.dirname(self.memory_storage_path)
        if memory_dir and not os.path.exists(memory_dir):
            os.makedirs(memory_dir)

        # Initialize memory storage
        if not os.path.exists(self.memory_storage_path):
            self._write_json(self.memory_storage_path, {
                "Agree": [],
                "Opposite": [],
                "Judge": []
            })

    def _read_json(self, file_path: str) -> Dict:
        """Read JSON file"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return {}

    def _write_json(self, file_path: str, data: Dict):
        """Write to JSON file"""
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

    def save_fact_check(self, query: str, agree_result: Dict,
                       opposite_result: Dict, judge_result: Dict) -> str:
        """Save a complete fact check session"""
        data = self._read_json(self.fact_storage_path)

        fact_entry = {
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "query": query,
            "agree_result": agree_result,
            "opposite_result": opposite_result,
            "judge_result": judge_result
        }

        data["facts"].append(fact_entry)
        self._write_json(self.fact_storage_path, data)

        return fact_entry["timestamp"]

    def get_all_facts(self) -> List[Dict]:
        """Retrieve all stored fact checks"""
        data = self._read_json(self.fact_storage_path)
        return data.get("facts", [])

    def get_fact_by_timestamp(self, timestamp: str) -> Optional[Dict]:
        """Retrieve a specific fact check by timestamp"""
        facts = self.get_all_facts()
        for fact in facts:
            if fact["timestamp"] == timestamp:
                return fact
        return None

    def add_agent_memory(self, agent_name: str, message: str):
        """Add a message to agent's memory (keeps last 5)"""
        data = self._read_json(self.memory_storage_path)

        if agent_name not in data:
            data[agent_name] = []

        data[agent_name].append(message)

        # Keep only last 5 messages
        if len(data[agent_name]) > 5:
            data[agent_name] = data[agent_name][-5:]

        self._write_json(self.memory_storage_path, data)

    def get_agent_memory(self, agent_name: str) -> List[str]:
        """Get agent's memory (last 5 messages)"""
        data = self._read_json(self.memory_storage_path)
        return data.get(agent_name, [])

    def clear_agent_memory(self, agent_name: str):
        """Clear specific agent's memory"""
        data = self._read_json(self.memory_storage_path)
        if agent_name in data:
            data[agent_name] = []
            self._write_json(self.memory_storage_path, data)

    def clear_all_memory(self):
        """Clear all agent memories"""
        self._write_json(self.memory_storage_path, {
            "Agree": [],
            "Opposite": [],
            "Judge": []
        })

    def get_recent_facts(self, limit: int = 10) -> List[Dict]:
        """Get most recent fact checks"""
        facts = self.get_all_facts()
        return facts[-limit:] if facts else []


# Global storage instance
storage = StorageManager()
