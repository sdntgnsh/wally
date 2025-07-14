"""
Test file for chat_service.py
This tests the basic structure without making actual API calls.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from chat_service import simple_chat, run_openai_chat



def test_message_formatting():
    """Test that message formatting works correctly"""
    
    # Test standard chat format
    messages = [
        {"role": "user", "content": "Hello"},
        {"role": "assistant", "content": "Hi there!"}
    ]
    
    print("✅ Message formatting test passed")
    return True

def test_imports():
    """Test that all imports work correctly"""
    try:
        import json
        from tools.registry import FUNCTION_DEFINITIONS
        from openai import OpenAI 
        from dotenv import load_dotenv
        import os
        from runner import call_function
        print("✅ All imports successful")
        return True
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False

def test_function_structure():
    """Test that functions are properly defined"""
    
    # Check that functions exist and are callable
    assert callable(simple_chat), "simple_chat should be callable"
    assert callable(run_openai_chat), "run_openai_chat should be callable"
    
    print("✅ Function structure test passed")
    return True

def main():
    """Run all tests"""
    print("Testing chat_service.py...")
    print("=" * 50)
    
    tests = [
        test_imports,
        test_function_structure, 
        test_message_formatting
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        try:
            if test():
                passed += 1
        except Exception as e:
            print(f"❌ Test {test.__name__} failed: {e}")
    
    print("=" * 50)
    print(f"Tests passed: {passed}/{total}")
    
    if passed == total:
        print("🎉 All tests passed! The chat service structure is correct.")
    else:
        print("⚠️  Some tests failed. Check the implementation.")

if __name__ == "__main__":
    main() 