"""
LangGraph Workflow for FactChecker
Orchestrates Agree, Opposite, and Judge agents
"""

from typing import TypedDict, Annotated
import operator
from langgraph.graph import StateGraph, START, END
from agents import AgreeAgent, OppositeAgent, JudgeAgent
from storage import storage


# Define the state structure
class FactCheckState(TypedDict):
    """State that flows through the graph"""
    query: str
    agree_result: dict
    opposite_result: dict
    judge_result: dict
    error: str


class FactCheckerWorkflow:
    """LangGraph workflow orchestrating all agents"""

    def __init__(self):
        self.agree_agent = AgreeAgent()
        self.opposite_agent = OppositeAgent()
        self.judge_agent = JudgeAgent()
        self.graph = self._build_graph()

    def _agree_node(self, state: FactCheckState) -> FactCheckState:
        """Agree agent node - finds supporting evidence"""
        print(f"[Workflow] Running Agree Agent for: {state['query']}")
        try:
            result = self.agree_agent.process(state["query"])
            state["agree_result"] = result
            print(f"[Workflow] Agree Agent completed: {len(result.get('sources', []))} sources found")
        except Exception as e:
            print(f"[Workflow] Agree Agent error: {str(e)}")
            state["agree_result"] = {
                "summary": f"Error: {str(e)}",
                "evidence_list": [],
                "sources": [],
                "images": []
            }
            state["error"] = f"Agree Agent: {str(e)}"
        return state

    def _opposite_node(self, state: FactCheckState) -> FactCheckState:
        """Opposite agent node - finds contradicting evidence"""
        print(f"[Workflow] Running Opposite Agent for: {state['query']}")
        try:
            result = self.opposite_agent.process(state["query"])
            state["opposite_result"] = result
            print(f"[Workflow] Opposite Agent completed: {len(result.get('sources', []))} sources found")
        except Exception as e:
            print(f"[Workflow] Opposite Agent error: {str(e)}")
            state["opposite_result"] = {
                "summary": f"Error: {str(e)}",
                "evidence_list": [],
                "sources": [],
                "images": []
            }
            if "error" in state:
                state["error"] += f" | Opposite Agent: {str(e)}"
            else:
                state["error"] = f"Opposite Agent: {str(e)}"
        return state

    def _judge_node(self, state: FactCheckState) -> FactCheckState:
        """Judge agent node - makes final verdict"""
        print(f"[Workflow] Running Judge Agent")
        try:
            result = self.judge_agent.process(
                state["query"],
                state.get("agree_result", {}),
                state.get("opposite_result", {})
            )
            state["judge_result"] = result
            print(f"[Workflow] Judge Agent decision: {result.get('decision', 'UNKNOWN')} "
                  f"(confidence: {result.get('confidence', 0):.2f})")
        except Exception as e:
            print(f"[Workflow] Judge Agent error: {str(e)}")
            state["judge_result"] = {
                "decision": "ERROR",
                "confidence": 0.0,
                "reasoning": f"Error during judgment: {str(e)}",
                "final_summary": "Unable to complete judgment due to error."
            }
            if "error" in state:
                state["error"] += f" | Judge Agent: {str(e)}"
            else:
                state["error"] = f"Judge Agent: {str(e)}"
        return state

    def _save_results_node(self, state: FactCheckState) -> FactCheckState:
        """Save results to storage"""
        print(f"[Workflow] Saving results to storage")
        try:
            storage.save_fact_check(
                query=state["query"],
                agree_result=state.get("agree_result", {}),
                opposite_result=state.get("opposite_result", {}),
                judge_result=state.get("judge_result", {})
            )
            print(f"[Workflow] Results saved successfully")
        except Exception as e:
            print(f"[Workflow] Storage error: {str(e)}")
            if "error" in state:
                state["error"] += f" | Storage: {str(e)}"
            else:
                state["error"] = f"Storage: {str(e)}"
        return state

    def _build_graph(self) -> StateGraph:
        """Build the LangGraph workflow"""
        # Create graph
        workflow = StateGraph(FactCheckState)

        # Add nodes
        workflow.add_node("agree", self._agree_node)
        workflow.add_node("opposite", self._opposite_node)
        workflow.add_node("judge", self._judge_node)
        workflow.add_node("save", self._save_results_node)

        # Define edges
        # Start -> both Agree and Opposite (parallel execution)
        workflow.set_entry_point("agree")
        workflow.add_edge("agree", "opposite")

        # Both -> Judge
        workflow.add_edge("opposite", "judge")

        # Judge -> Save -> End
        workflow.add_edge("judge", "save")
        workflow.add_edge("save", END)

        return workflow.compile()

    def run(self, query: str) -> dict:
        """
        Run the complete fact-checking workflow

        Args:
            query: The factual statement to check

        Returns:
            dict with keys: query, agree_result, opposite_result, judge_result, error (optional)
        """
        print(f"\n[Workflow] Starting fact check for: '{query}'")
        print("=" * 80)

        # Initialize state
        initial_state = {
            "query": query,
            "agree_result": {},
            "opposite_result": {},
            "judge_result": {},
            "error": ""
        }

        # Run the graph
        final_state = self.graph.invoke(initial_state)

        print("=" * 80)
        print(f"[Workflow] Fact check completed\n")

        return final_state


# Create singleton instance
workflow = FactCheckerWorkflow()


def check_fact(query: str) -> dict:
    """
    Convenience function to run fact checking

    Args:
        query: The factual statement to check

    Returns:
        Complete results from all agents
    """
    return workflow.run(query)
