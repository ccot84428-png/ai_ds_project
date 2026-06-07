#!/bin/bash

# SUTRA Vision Agent - Setup Script
# यह स्क्रिप्ट पूरे project को setup करता है

echo "🚀 SUTRA Vision Agent - Setup Script"
echo "======================================"

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check prerequisites
echo -e "${YELLOW}Checking prerequisites...${NC}"

# Check Node.js
if ! command -v node &> /dev/null; then
    echo -e "${RED}❌ Node.js is not installed${NC}"
    exit 1
fi
echo -e "${GREEN}✓ Node.js found: $(node -v)${NC}"

# Check Python
if ! command -v python &> /dev/null; then
    echo -e "${RED}❌ Python is not installed${NC}"
    exit 1
fi
echo -e "${GREEN}✓ Python found: $(python --version)${NC}"

# Check Docker
if ! command -v docker &> /dev/null; then
    echo -e "${RED}❌ Docker is not installed${NC}"
    exit 1
fi
echo -e "${GREEN}✓ Docker found: $(docker --version)${NC}"

# Setup environment
echo -e "\n${YELLOW}Setting up environment...${NC}"
if [ ! -f .env ]; then
    cp .env.example .env
    echo -e "${GREEN}✓ Created .env file (edit with your configuration)${NC}"
else
    echo -e "${GREEN}✓ .env file already exists${NC}"
fi

# Create directories
echo -e "\n${YELLOW}Creating necessary directories...${NC}"
mkdir -p logs
mkdir -p data
mkdir -p frontend/react-app/node_modules
mkdir -p backend/node-server/node_modules
mkdir -p backend/python-service/venv
echo -e "${GREEN}✓ Directories created${NC}"

# Install Node.js dependencies
echo -e "\n${YELLOW}Installing Node.js dependencies...${NC}"

echo "Installing backend dependencies..."
cd backend/node-server
npm install
cd ../../

echo "Installing frontend dependencies..."
cd frontend/react-app
npm install
cd ../../

echo -e "${GREEN}✓ Node dependencies installed${NC}"

# Setup Python virtual environment
echo -e "\n${YELLOW}Setting up Python environment...${NC}"
cd backend/python-service
python -m venv venv

# Activate venv based on OS
if [[ "$OSTYPE" == "msys" || "$OSTYPE" == "win32" ]]; then
    source venv/Scripts/activate
else
    source venv/bin/activate
fi

pip install -r requirements.txt
deactivate
cd ../../
echo -e "${GREEN}✓ Python environment setup${NC}"

# Build Docker images
echo -e "\n${YELLOW}Building Docker images (optional - skip with Ctrl+C)...${NC}"
docker-compose build || true

# Print summary
echo -e "\n${GREEN}✅ Setup completed successfully!${NC}"
echo ""
echo "📋 Next steps:"
echo "1. Edit .env file with your configuration"
echo "2. Run: docker-compose up -d"
echo "3. Access frontend at: http://localhost:5173"
echo "4. Access API at: http://localhost:3000/api"
echo "5. Access Python service at: http://localhost:5000"
echo ""
echo "📚 Documentation:"
echo "- Setup Guide: ./docs/SETUP_GUIDE.md"
echo "- Architecture: ./docs/ARCHITECTURE.md"
echo "- API Docs: ./docs/API_DOCS.md"
echo ""
echo "🆘 Need help?"
echo "- Check ./docs/SETUP_GUIDE.md for detailed instructions"
echo "- Review error logs in ./logs/ directory"
echo ""
