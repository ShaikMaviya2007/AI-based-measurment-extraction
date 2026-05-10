#!/bin/bash
# Quick API test script

API_URL="http://localhost:8000"
API_KEY="test-key"  # Change to your API key

echo "Testing Body Measurement API..."
echo ""

# Test health endpoint
echo "1. Testing health endpoint..."
curl -s "$API_URL/health" | jq .
echo ""

# Test measurement endpoint (requires actual image files)
if [ -f "test_images/front.jpg" ]; then
    echo "2. Testing measurement endpoint..."
    curl -X POST "$API_URL/api/v1/measure" \
        -H "X-API-Key: $API_KEY" \
        -F "front=@test_images/front.jpg" \
        -F "side=@test_images/side.jpg" \
        -F "back=@test_images/back.jpg" \
        -F "top=@test_images/top.jpg" \
        -F "height_cm=175" \
        | jq .
else
    echo "2. Skipping measurement test (test images not found)"
    echo "   Create test_images/ directory with front.jpg, side.jpg, back.jpg, top.jpg"
fi

echo ""
echo "Done!"
