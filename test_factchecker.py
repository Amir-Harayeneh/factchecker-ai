"""
Test script for FactChecker system
Tests basic functionality of agents and workflow
"""

import sys
import os
# Set UTF-8 encoding for Windows console
if os.name == 'nt':
    import sys
    sys.stdout.reconfigure(encoding='utf-8') if hasattr(sys.stdout, 'reconfigure') else None

from langgraph_workflow import check_fact


def test_simple_fact():
    """Test with a simple factual statement"""
    print("=" * 80)
    print("Testing FactChecker with: 'Water boils at 100 degrees Celsius'")
    print("=" * 80)

    try:
        result = check_fact("Water boils at 100 degrees Celsius at sea level")

        print("\n✅ TEST COMPLETED SUCCESSFULLY\n")

        print("AGREE AGENT SUMMARY:")
        print(result.get('agree_result', {}).get('summary', 'No summary'))
        print(f"Sources found: {len(result.get('agree_result', {}).get('sources', []))}")

        print("\nOPPOSITE AGENT SUMMARY:")
        print(result.get('opposite_result', {}).get('summary', 'No summary'))
        print(f"Sources found: {len(result.get('opposite_result', {}).get('sources', []))}")

        print("\nJUDGE DECISION:")
        judge = result.get('judge_result', {})
        print(f"Verdict: {judge.get('decision', 'UNKNOWN')}")
        print(f"Confidence: {judge.get('confidence', 0):.2f}")
        print(f"Reasoning: {judge.get('reasoning', 'No reasoning')}")

        if result.get('error'):
            print(f"\n⚠️  Warnings: {result['error']}")

        return True

    except Exception as e:
        print(f"\n❌ TEST FAILED: {str(e)}")
        import traceback
        traceback.print_exc()
        return False


def test_api_connection():
    """Test basic API connectivity"""
    print("=" * 80)
    print("Testing Liara API Connection")
    print("=" * 80)

    try:
        from base_agent import BaseAgent

        test_agent = BaseAgent("TestAgent", "You are a test agent. Respond with 'OK'.")
        messages = [
            {"role": "system", "content": "You are a test agent."},
            {"role": "user", "content": "Say OK if you can read this."}
        ]

        response = test_agent._call_liara_api(messages)
        print(f"\n✅ API Connection Successful!")
        print(f"Response: {response[:100]}...")
        return True

    except Exception as e:
        print(f"\n❌ API Connection Failed: {str(e)}")
        return False


def test_storage():
    """Test storage system"""
    print("=" * 80)
    print("Testing Storage System")
    print("=" * 80)

    try:
        from storage import StorageManager

        storage = StorageManager()

        # Test memory operations
        storage.add_agent_memory("TestAgent", "Test message 1")
        storage.add_agent_memory("TestAgent", "Test message 2")

        memory = storage.get_agent_memory("TestAgent")
        print(f"\n✅ Storage Test Passed!")
        print(f"Memory entries: {len(memory)}")

        # Clean up
        storage.clear_agent_memory("TestAgent")
        return True

    except Exception as e:
        print(f"\n❌ Storage Test Failed: {str(e)}")
        return False


def main():
    """Run all tests"""
    print("\n" + "=" * 80)
    print("FACTCHECKER SYSTEM TESTS")
    print("=" * 80 + "\n")

    tests = [
        ("Storage System", test_storage),
        ("API Connection", test_api_connection),
        ("Complete Workflow", test_simple_fact)
    ]

    results = []

    for test_name, test_func in tests:
        print(f"\n{'=' * 80}")
        print(f"Running: {test_name}")
        print('=' * 80)

        success = test_func()
        results.append((test_name, success))

        print("\n")

    # Summary
    print("\n" + "=" * 80)
    print("TEST SUMMARY")
    print("=" * 80)

    for test_name, success in results:
        status = "✅ PASSED" if success else "❌ FAILED"
        print(f"{status} - {test_name}")

    total_passed = sum(1 for _, success in results if success)
    print(f"\nTotal: {total_passed}/{len(results)} tests passed")

    if total_passed == len(results):
        print("\n🎉 All tests passed! System is ready to use.")
        return 0
    else:
        print("\n⚠️  Some tests failed. Please check the errors above.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
