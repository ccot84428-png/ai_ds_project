# 📚 SUTRA Vision Agent - Setup Guide

## Prerequisites

- **Node.js**: 18.x or higher
- **Python**: 3.10 or higher
- **Docker**: Latest version
- **Docker Compose**: Latest version
- **Git**: For version control

---

## 🚀 Quick Start (Docker)

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/SUTRA-Vision-Agent.git
cd SUTRA-Vision-Agent
```

### 2. Setup Environment
```bash
cp .env.example .env
# Edit .env with your configuration
```

### 3. Start with Docker Compose
```bash
docker-compose up -d
```

### 4. Verify Services
```bash
# Check if all services are running
docker-compose ps

# View logs
docker-compose logs -f
```

### 5. Access the Application
- **Frontend**: http://localhost:5173
- **Backend API**: http://localhost:3000/api
- **Python Service**: http://localhost:5000
- **WebSocket**: ws://localhost:3001
- **Ollama**: http://localhost:11434

---

## 🛠️ Manual Setup (Local Development)

### Backend Setup

#### 1. Node.js Server
```bash
cd backend/node-server
npm install

# Create .env file
cp ../../.env.example .env

# Start development server
npm run dev
```

#### 2. Python Service
```bash
cd backend/python-service

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Start service
python main.py
```

### Frontend Setup

```bash
cd frontend/react-app

# Install dependencies
npm install

# Start development server
npm run dev
```

---

## 📦 Installing LLM Models

### Using Ollama (Recommended)

```bash
# Pull LLaMA2 model
ollama pull llama2

# Pull Mistral model (faster)
ollama pull mistral

# Test model
curl http://localhost:11434/api/tags
```

### Alternative: Using Hugging Face

```python
from transformers import AutoModelForCausalLM, AutoTokenizer

model_name = "mistralai/Mistral-7B"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(model_name)
```

---

## 🗄️ Database Setup

### MongoDB
```bash
# Local MongoDB
mongod --dbpath /path/to/data

# Or using Docker
docker run -d -p 27017:27017 \
  -e MONGO_INITDB_ROOT_USERNAME=admin \
  -e MONGO_INITDB_ROOT_PASSWORD=password \
  mongo:7.0
```

### PostgreSQL
```bash
# Local PostgreSQL
psql -U postgres -h localhost

# Or using Docker (included in docker-compose)
```

### Redis
```bash
# Local Redis
redis-server

# Or using Docker (included in docker-compose)
```

---

## ✅ Verification

### Check Backend Health
```bash
curl http://localhost:3000/health
```

### Check Python Service
```bash
curl http://localhost:5000/health
```

### Test API Endpoints
```bash
# Authentication
curl -X POST http://localhost:3000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email":"user@example.com","password":"password"}'

# Get Guidance
curl -X POST http://localhost:3000/api/guidance/ask \
  -H "Content-Type: application/json" \
  -d '{"query":"How do I learn React?"}'
```

---

## 🐛 Troubleshooting

### Port Already in Use
```bash
# Find process using port
lsof -i :3000
# Kill process
kill -9 <PID>
```

### Docker Issues
```bash
# Clean up all containers
docker-compose down -v

# Rebuild images
docker-compose build --no-cache

# Start fresh
docker-compose up -d
```

### Database Connection Error
```bash
# Check MongoDB is running
docker-compose ps mongodb

# Check logs
docker-compose logs mongodb
```

---

## 📖 Next Steps

1. Read [API Documentation](./API_DOCS.md)
2. Explore [Vision & Features](./VISION.md)
3. Start with [Dashboard](../frontend/react-app)
4. Deploy using [Deployment Guide](./DEPLOYMENT.md)

---

## 🆘 Getting Help

- Check logs: `docker-compose logs <service>`
- GitHub Issues: Create a new issue
- Documentation: Read related MD files
- Discord/Slack: Join our community (when available)
