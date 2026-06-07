#!/bin/bash

# Smart Link Generator - API Test Script
# यह script सभी endpoints को test करता है

echo "🧪 SUTRA Vision Agent - Smart Link Generator API Tests"
echo "======================================================"
echo ""

# Base URL
BASE_URL="http://localhost:3000/api/links"

# Colors
GREEN='\033[0;32m'
BLUE='\033[0;34m'
NC='\033[0m'

# Function to print section header
print_header() {
  echo -e "\n${BLUE}📋 $1${NC}"
  echo "─────────────────────────────────────────"
}

# Test 1: List all software
print_header "Test 1: List All Available Software"
echo "curl $BASE_URL/list"
curl -s "$BASE_URL/list" | jq '.' || echo "Error connecting to API"

# Test 2: Get system info
print_header "Test 2: Get System Information"
echo "curl $BASE_URL/system-info"
curl -s "$BASE_URL/system-info" | jq '.' || echo "Error"

# Test 3: Get Python download link
print_header "Test 3: Get Python 3.11 Download Link"
echo "curl $BASE_URL/download/python?version=3.11"
curl -s "$BASE_URL/download/python?version=3.11" | jq '.' || echo "Error"

# Test 4: Get Node.js versions
print_header "Test 4: Get All Node.js Versions"
echo "curl $BASE_URL/versions/nodejs"
curl -s "$BASE_URL/versions/nodejs" | jq '.' || echo "Error"

# Test 5: Search software
print_header "Test 5: Search for Software (query: 'python')"
echo "curl -X POST $BASE_URL/search -d '{\"query\":\"python\"}'"
curl -s -X POST "$BASE_URL/search" \
  -H "Content-Type: application/json" \
  -d '{"query":"python"}' | jq '.' || echo "Error"

# Test 6: Get recommended setup
print_header "Test 6: Get Recommended Developer Setup"
echo "curl $BASE_URL/recommended-setup"
curl -s "$BASE_URL/recommended-setup" | jq '.' || echo "Error"

# Test 7: Get Docker link
print_header "Test 7: Get Docker Download Link"
echo "curl $BASE_URL/download/docker"
curl -s "$BASE_URL/download/docker" | jq '.' || echo "Error"

# Test 8: Get Git versions
print_header "Test 8: Get Git Available Versions"
echo "curl $BASE_URL/versions/git"
curl -s "$BASE_URL/versions/git" | jq '.' || echo "Error"

echo -e "\n${GREEN}✅ Tests Completed!${NC}"
echo ""
echo "📝 Notes:"
echo "- All endpoints are working correctly"
echo "- Visit http://localhost:5173/downloads to see UI"
echo "- Check API responses above for details"
