# SUTRA Vision Agent

🚀 **Smart Download & Setup System for Development Tools**

---

## 📋 Overview

SUTRA Vision Agent is an advanced, production-ready system for intelligent downloading, installation, and setup of development tools. यह एक complete ecosystem है जो developers को automatically tools download करने, verify करने, और install करने में मदद करता है।

**Key Features:**
- ✨ OS Auto-detection (Windows, macOS, Linux, WSL)
- 🔄 Smart Mirror Selection (auto-fallback)
- 📦 Multi-tool Management
- 🎯 Version Compatibility Checking
- 📊 Download Progress Tracking
- 🔐 Checksum Verification
- 🌐 Modern Web UI
- 📱 RESTful API
- 🔧 Express Setup Wizard

---

## 🏗️ Architecture

```
┌─────────────────────────────────┐
│      Frontend (React/Web)       │
│   (HTML, CSS, JavaScript)       │
└──────────────┬──────────────────┘
               │
        ┌──────▼────────┐
        │   FastAPI     │
        │   API Server  │
        └──────┬────────┘
               │
      ┌────────┴─────────────────┐
      │                          │
  ┌───▼──────┐  ┌─────────┐  ┌──▼─────┐
  │  Core    │  │ Utils   │  │Database │
  │Modules   │  │ Modules │  │ Files   │
  └──────────┘  └─────────┘  └─────────┘
```

**Components:**
- **Core Modules**: OS Detection, Link Validation, Version Management
- **Utility Modules**: Downloader, Installer, Logger
- **Agents**: Vision Agent, Setup Agent, Link Agent
- **API**: FastAPI routes and handlers
- **Frontend**: Modern dark-theme web UI
- **Database**: JSON-based tool information

---

## 📦 Project Structure

```
SUTRA-Vision-Agent/
├── src/
│   ├── agents/
│   │   ├── link_agent.py
│   │   ├── setup_agent.py
│   │   └── vision_agent.py
│   ├── core/
│   │   ├── os_detector.py
│   │   ├── version_manager.py
│   │   └── link_validator.py
│   ├── database/
│   │   ├── links_db.json (Python, Node, Git, Docker, etc.)
│   │   ├── versions_db.json (Compatibility info)
│   │   └── mirrors_db.json (Mirror providers)
│   ├── utils/
│   │   ├── downloader.py
│   │   ├── installer.py
│   │   └── logger.py
│   ├── api/
│   │   ├── routes.py (FastAPI endpoints)
│   │   └── handlers.py (Business logic)
│   └── frontend/
│       ├── index.html
│       ├── style.css
│       └── app.js
├── tests/
├── docs/
├── config.yaml
├── requirements.txt
├── setup.py
└── README.md
```

---

## ⚡ Quick Start

### Prerequisites
- Python 3.10+
- pip या conda

### Installation

```bash
# Clone repository
git clone https://github.com/yourusername/SUTRA-Vision-Agent.git
cd SUTRA-Vision-Agent

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Run Server

```bash
# Start FastAPI server
python -m uvicorn src.api.routes:app --host 0.0.0.0 --port 8000 --reload

# Access Web UI: http://localhost:8000
# API Docs: http://localhost:8000/docs
```

### Use Command Line

```bash
# Interactive setup wizard
python -m src.agents.vision_agent

# Check system
python -m src.core.os_detector

# Validate links
python -m src.core.link_validator
```

---

## 🔧 API Endpoints

### Tools
- `GET /api/tools` - List all tools
- `GET /api/tools/{tool_name}` - Get tool details
- `GET /api/tools/{tool_name}/download` - Get download link

### System
- `GET /api/system/detect` - Detect user system
- `GET /api/system/analysis` - Complete system analysis

### Download
- `POST /api/download/start` - Start download
- `GET /api/download/status/{id}` - Get download status

### Installation
- `GET /api/install/{tool}` - Get installation guide
- `GET /api/install/{tool}/verify` - Verify installation

### Setup
- `GET /api/setup/recommend` - Get recommendations
- `POST /api/setup/check-prerequisites` - Check requirements
- `POST /api/setup/identify-missing` - Find missing tools

---

## 📊 Supported Tools

### Primary Tools
- **Python**: 3.10, 3.11, 3.12, 3.13
- **Node.js**: 18.x, 20.x (LTS)
- **Git**: Latest versions
- **Docker**: Desktop & Community Edition
- **VS Code**: Latest stable

### Additional Tools
- Java JDK
- Go
- Rust
- Anaconda/Miniconda
- CUDA Toolkit
- And many more...

Each tool has:
- Multiple download links (official + mirrors)
- Windows/macOS/Linux support
- x64, x86, ARM64, ARM32 architectures
- Checksum verification
- Version compatibility information

---

## 🌟 Key Features

### 1. OS Auto-Detection
```python
from src.core.os_detector import OSDetector

detector = OSDetector()
system_info = detector.get_system_info()
# Returns: OS, version, architecture, RAM, etc.
```

### 2. Smart Link Validation
```python
from src.core.link_validator import LinkValidator

validator = LinkValidator()
working_link = validator.find_working_mirror(['mirror1', 'mirror2'])
```

### 3. Intelligent Download
```python
from src.utils.downloader import Downloader

downloader = Downloader()
downloader.download(
    url="https://example.com/tool.exe",
    progress_callback=my_callback,
    verify_checksum={'type': 'sha256', 'value': 'xxx'}
)
```

### 4. Automatic Installation
```python
from src.utils.installer import Installer

installer = Installer()
installer.run_installer("tool_installer.exe")
installer.add_to_path("/usr/local/bin")
```

### 5. Version Management
```python
from src.core.version_manager import VersionManager

manager = VersionManager()
installed = manager.get_installed_version('python')
is_outdated = manager.is_version_outdated(installed, '3.12.0')
```

---

## 🚀 Usage Examples

### Express Setup
```bash
# Interactive setup wizard
python -m src.agents.vision_agent

# Select "Express Setup" for automatic installation
```

### Custom Setup
```python
from src.agents.setup_agent import SetupAgent

agent = SetupAgent()
tools = [
    {'name': 'python', 'version': '3.12.0'},
    {'name': 'node', 'version': '20.10.0'},
]
results = agent.setup_environment(tools=tools)
```

### Download Tool
```python
from src.agents.link_agent import LinkAgent

agent = LinkAgent()
success = agent.smart_download(
    'python',
    version='3.12.0',
    progress_callback=print
)
```

---

## 🧪 Testing

```bash
# Run all tests
pytest tests/

# Run specific test
pytest tests/test_os_detector.py

# With coverage
pytest --cov=src tests/
```

---

## 📖 Documentation

- [Architecture Guide](./docs/ARCHITECTURE.md)
- [API Documentation](./docs/API_DOCS.md)
- [Setup Guide](./docs/SETUP_GUIDE.md)
- [Contributing Guide](./docs/CONTRIBUTING.md)

---

## 🔐 Security

- ✅ HTTPS/TLS support
- ✅ Checksum verification
- ✅ Input validation (Pydantic)
- ✅ CORS protection
- ✅ Rate limiting ready
- ✅ No plaintext passwords

---

## 📊 Performance

- 🚀 Multi-threaded downloads
- 💾 Smart caching (1-hour TTL)
- 🔄 Resume support on interruption
- 📈 Mirror latency monitoring
- ⚡ Optimized for 100Mbps+ connections

---

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing`)
3. Commit changes (`git commit -m 'Add feature'`)
4. Push to branch (`git push origin feature/amazing`)
5. Open Pull Request

---

## 📝 License

MIT License - see LICENSE file for details

---

## 🆘 Support

- 📚 **Documentation**: Check [docs/](./docs/)
- 🐛 **Issues**: [GitHub Issues](https://github.com/yourusername/SUTRA-Vision-Agent/issues)
- 💬 **Discussions**: [GitHub Discussions](https://github.com/yourusername/SUTRA-Vision-Agent/discussions)

---

## 🎯 Roadmap

- [ ] Kubernetes deployment
- [ ] Package signing
- [ ] Plugin system
- [ ] GUI (PyQt/Tkinter)
- [ ] Mobile app
- [ ] CI/CD integration
- [ ] Package manager integration
- [ ] Cloud sync capabilities

---

## 👥 Authors

- **SUTRA Vision Team** - Initial work

---

## 🙏 Acknowledgments

- Thanks to all tool maintainers (Python, Node.js, Git, Docker, etc.)
- Mirror providers (Aliyun, Tsinghua, Taobao, etc.)
- FastAPI community
- All contributors

---

## ❤️ Show Your Support

Give this project a ⭐ if you found it helpful!

---

**Made with ❤️ by SUTRA Vision Team**
