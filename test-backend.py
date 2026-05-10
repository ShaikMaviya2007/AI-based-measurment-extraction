#!/usr/bin/env python3
"""
Quick test script to verify backend is working
"""
import requests
import sys

def test_backend():
    base_url = "http://localhost:8000"
    
    print("Testing Backend API...")
    print("=" * 50)
    
    # Test 1: Health check
    print("\n1. Testing /health endpoint...")
    try:
        response = requests.get(f"{base_url}/health", timeout=5)
        if response.status_code == 200:
            print(f"   [OK] Health check passed: {response.json()}")
        else:
            print(f"   [FAIL] Health check failed: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("   [ERROR] Cannot connect to backend. Is it running?")
        print("   Start with: cd backend && uvicorn main:app --reload")
        return False
    except Exception as e:
        print(f"   [ERROR] Error: {e}")
        return False
    
    # Test 2: API key check
    print("\n2. Testing API key requirement...")
    try:
        # Try without API key
        response = requests.post(f"{base_url}/api/v1/measure", timeout=5)
        if response.status_code == 401:
            data = response.json()
            if "API key" in data.get("detail", ""):
                print("   [WARN] API key required (but should be disabled for dev)")
                print(f"   Response: {data}")
        elif response.status_code == 422:
            print("   [OK] API key not required (dev mode) - Good!")
            print("   (422 is expected - missing required files)")
        else:
            print(f"   Status: {response.status_code}")
    except Exception as e:
        print(f"   Error: {e}")
    
    # Test 3: Check API docs
    print("\n3. Testing API documentation...")
    try:
        response = requests.get(f"{base_url}/docs", timeout=5)
        if response.status_code == 200:
            print("   [OK] API docs available at http://localhost:8000/docs")
        else:
            print(f"   [WARN] API docs returned: {response.status_code}")
    except Exception as e:
        print(f"   Error: {e}")
    
    print("\n" + "=" * 50)
    print("[SUCCESS] Backend is running!")
    print("\nNext steps:")
    print("1. Make sure frontend is running: cd frontend && npm.cmd run dev")
    print("2. Open: http://localhost:3000")
    print("3. Try uploading images")
    
    return True

if __name__ == "__main__":
    try:
        import requests
    except ImportError:
        print("Installing requests...")
        import subprocess
        subprocess.check_call([sys.executable, "-m", "pip", "install", "requests"])
        import requests
    
    success = test_backend()
    sys.exit(0 if success else 1)
