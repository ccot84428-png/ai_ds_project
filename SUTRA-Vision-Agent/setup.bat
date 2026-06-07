@echo off
REM SUTRA Vision Agent - Setup Script for Windows

echo.
echo 🚀 SUTRA Vision Agent - Setup Script (Windows)
echo ================================================
echo.

REM Check prerequisites
echo ⏳ Checking prerequisites...

where node >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo ❌ Node.js is not installed
    echo Please install Node.js from https://nodejs.org/
    exit /b 1
)
echo ✓ Node.js found: 
node --version

where python >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo ❌ Python is not installed
    echo Please install Python from https://www.python.org/
    exit /b 1
)
echo ✓ Python found:
python --version

where docker >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo ❌ Docker is not installed
    echo Please install Docker from https://www.docker.com/
    exit /b 1
)
echo ✓ Docker found:
docker --version

REM Setup environment
echo.
echo ⏳ Setting up environment...
if not exist .env (
    copy .env.example .env
    echo ✓ Created .env file (edit with your configuration)
) else (
    echo ✓ .env file already exists
)

REM Create directories
echo.
echo ⏳ Creating necessary directories...
if not exist logs mkdir logs
if not exist data mkdir data
if not exist frontend\react-app\node_modules mkdir frontend\react-app\node_modules
if not exist backend\node-server\node_modules mkdir backend\node-server\node_modules
if not exist backend\python-service\venv mkdir backend\python-service\venv
echo ✓ Directories created

REM Install Node.js dependencies
echo.
echo ⏳ Installing Node.js dependencies...

echo Installing backend dependencies...
cd backend\node-server
call npm install
cd ..\..

echo Installing frontend dependencies...
cd frontend\react-app
call npm install
cd ..\..

echo ✓ Node dependencies installed

REM Setup Python virtual environment
echo.
echo ⏳ Setting up Python environment...
cd backend\python-service
python -m venv venv
call venv\Scripts\activate.bat
pip install -r requirements.txt
call venv\Scripts\deactivate.bat
cd ..\..
echo ✓ Python environment setup

REM Print summary
echo.
echo ✅ Setup completed successfully!
echo.
echo 📋 Next steps:
echo 1. Edit .env file with your configuration
echo 2. Run: docker-compose up -d
echo 3. Access frontend at: http://localhost:5173
echo 4. Access API at: http://localhost:3000/api
echo 5. Access Python service at: http://localhost:5000
echo.
echo 📚 Documentation:
echo - Setup Guide: ./docs/SETUP_GUIDE.md
echo - Architecture: ./docs/ARCHITECTURE.md
echo - API Docs: ./docs/API_DOCS.md
echo.
echo 🆘 Need help?
echo - Check ./docs/SETUP_GUIDE.md for detailed instructions
echo - Review error logs in ./logs/ directory
echo.
