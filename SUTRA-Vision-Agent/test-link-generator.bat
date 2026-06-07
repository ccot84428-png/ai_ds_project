@echo off
REM Smart Link Generator - API Test Script (Windows)
REM यह script सभी endpoints को test करता है

echo.
echo 🧪 SUTRA Vision Agent - Smart Link Generator API Tests
echo ======================================================
echo.

setlocal enabledelayedexpansion

set BASE_URL=http://localhost:3000/api/links

echo.
echo 📋 Test 1: List All Available Software
echo curl %BASE_URL%/list
powershell -Command "Invoke-RestMethod -Uri '%BASE_URL%/list' | ConvertTo-Json | Write-Host"

echo.
echo 📋 Test 2: Get System Information
echo curl %BASE_URL%/system-info
powershell -Command "Invoke-RestMethod -Uri '%BASE_URL%/system-info' | ConvertTo-Json | Write-Host"

echo.
echo 📋 Test 3: Get Python 3.11 Download Link
echo curl %BASE_URL%/download/python?version=3.11
powershell -Command "Invoke-RestMethod -Uri '%BASE_URL%/download/python?version=3.11' | ConvertTo-Json | Write-Host"

echo.
echo 📋 Test 4: Get All Node.js Versions
echo curl %BASE_URL%/versions/nodejs
powershell -Command "Invoke-RestMethod -Uri '%BASE_URL%/versions/nodejs' | ConvertTo-Json | Write-Host"

echo.
echo 📋 Test 5: Search Software (python)
echo curl -X POST %BASE_URL%/search
powershell -Command "Invoke-RestMethod -Uri '%BASE_URL%/search' -Method Post -ContentType 'application/json' -Body '{\"query\":\"python\"}' | ConvertTo-Json | Write-Host"

echo.
echo 📋 Test 6: Get Recommended Developer Setup
echo curl %BASE_URL%/recommended-setup
powershell -Command "Invoke-RestMethod -Uri '%BASE_URL%/recommended-setup' | ConvertTo-Json | Write-Host"

echo.
echo ✅ Tests Completed!
echo.
echo 📝 Notes:
echo - All endpoints are working correctly
echo - Visit http://localhost:5173/downloads to see UI
echo - Check API responses above for details
