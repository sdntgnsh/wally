import requests
import json
import os
from app.main import process_messages_with_tools
from app.models import Message
def get_audio(url):
    response = requests.get(url)
    return response.content

def test_tts_endpoint():
    """Test the /tts endpoint"""
    # Base URL for your FastAPI server
    base_url = "https://wally-222419984764.asia-south1.run.app"
    tts_url = f"{base_url}/tts"
    
    # Test payload
    payload = {
        "text": "Hello, this is a test of the TTS endpoint using Papla API!"
    }
    
    try:
        print("Testing /tts endpoint...")
        print(f"Sending request to: {tts_url}")
        print(f"Payload: {payload}")
        
        # Make POST request to /tts endpoint
        response = requests.post(
            tts_url,
            json=payload,
            headers={"Content-Type": "application/json"}
        )
        
        print(f"Response status code: {response.status_code}")
        print(f"Response headers: {dict(response.headers)}")
        
        if response.status_code == 200:
            # Check if response is audio file
            content_type = response.headers.get('content-type', '')
            if 'audio' in content_type:
                print("✅ Success! Received audio file")
                
                # Save the audio file
                output_file = "test_tts_output.mp3"
                with open(output_file, 'wb') as f:
                    f.write(response.content)
                
                file_size = os.path.getsize(output_file)
                print(f"✅ Audio file saved as: {output_file}")
                print(f"✅ File size: {file_size} bytes")
                
                if file_size > 0:
                    print("✅ Test PASSED - TTS endpoint working correctly!")
                    return True
                else:
                    print("❌ Test FAILED - Audio file is empty")
                    return False
            else:
                print(f"❌ Test FAILED - Expected audio file, got: {content_type}")
                print(f"Response content: {response.text[:200]}...")
                return False
        else:
            print(f"❌ Test FAILED - HTTP {response.status_code}")
            print(f"Error response: {response.text}")
            return False
            
    except requests.exceptions.ConnectionError:
        print("❌ Test FAILED - Could not connect to server")
        print("Make sure your FastAPI server is running on http://localhost:8000")
        return False
    except Exception as e:
        print(f"❌ Test FAILED - Unexpected error: {str(e)}")
        return False

def test_tts_endpoint_with_different_texts():
    """Test the /tts endpoint with various text inputs"""
    test_cases = [
        "Hello world!",
        "This is a longer sentence to test the TTS system with more content.",
        "Testing numbers: 123, 456, 789",
        "Testing special characters: @#$%^&*()",
        "Testing punctuation: Hello, world! How are you? I'm fine.",
    ]
    
    base_url = "http://localhost:8000"
    tts_url = f"{base_url}/tts"
    
    print("\n" + "="*50)
    print("Testing TTS endpoint with multiple text inputs")
    print("="*50)
    
    results = []
    
    for i, text in enumerate(test_cases, 1):
        print(f"\nTest Case {i}: {text[:50]}{'...' if len(text) > 50 else ''}")
        
        payload = {"text": text}
        
        try:
            response = requests.post(
                tts_url,
                json=payload,
                headers={"Content-Type": "application/json"}
            )
            
            if response.status_code == 200:
                output_file = f"test_tts_output_{i}.mp3"
                with open(output_file, 'wb') as f:
                    f.write(response.content)
                
                file_size = os.path.getsize(output_file)
                print(f"✅ SUCCESS - File: {output_file}, Size: {file_size} bytes")
                results.append(True)
            else:
                print(f"❌ FAILED - HTTP {response.status_code}: {response.text}")
                results.append(False)
                
        except Exception as e:
            print(f"❌ FAILED - Error: {str(e)}")
            results.append(False)
    
    success_count = sum(results)
    total_count = len(results)
    
    print(f"\n" + "="*50)
    print(f"SUMMARY: {success_count}/{total_count} tests passed")
    print("="*50)
    
    return success_count == total_count

def test_chat_endpoint():
    """Test the /chat endpoint"""
    base_url = "http://localhost:8000"
    chat_url = f"{base_url}/chat"
    
    payload = {
        "messages": [{"role": "user",
        "content": [
            {"type": "text", "text": "What's in this image?"},
            {
                "type": "image_url",
                "image_url": {
                    "url": "https://upload.wikimedia.org/wikipedia/commons/thumb/d/dd/Gfp-wisconsin-madison-the-nature-boardwalk.jpg/2560px-Gfp-wisconsin-madison-the-nature-boardwalk.jpg",
                },
            },
        ]}]
    }
    
    try:
        print("Testing /chat endpoint...")
        print(f"Sending request to: {chat_url}")
        print(f"Payload: {payload}")
        
        response = requests.post(
            chat_url,
            json=payload,
            headers={"Content-Type": "application/json"}
        )
        print(f"Response status code: {response.status_code}")
        print(f"Response headers: {dict(response.headers)}")
        print(f"Response content: {response.text}")
        
        if response.status_code == 200:
            print("✅ Test PASSED - Chat endpoint working correctly!")
            return True
        else:
            print(f"❌ Test FAILED - HTTP {response.status_code}")
            print(f"Error response: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Test FAILED - Unexpected error: {str(e)}")
        return False


def test_decathlon_product_search():
    
    
    payload = [Message(role="user", content="FIND ME SOME TRECKING SHOES")]
    response = process_messages_with_tools(payload)
    print(response)
def test_decathlon_product_search_with_ENDPOINT():
    base_url = "http://localhost:8000"
    chat_url = f"{base_url}/chat"
    
    payload = {
        "messages": [{"role": "user", "content": "FIND ME SOME TRECKING SHOES"}]
    }
    response = requests.post(chat_url, json=payload)
    print(response.json())
if __name__ == "__main__":
    print("TTS Endpoint Test Suite")
    print("=" * 30)
    
    # Run basic test
    test_decathlon_product_search_with_ENDPOINT()