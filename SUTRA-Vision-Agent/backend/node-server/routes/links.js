/**
 * Link Generator Service - Backend
 * Provides optimized download links based on user's system
 */

const os = require('os');
const express = require('express');
const router = express.Router();
const logger = require('../utils/logger');

// ============================================================
// DOWNLOAD LINKS DATABASE
// ============================================================

const DOWNLOAD_LINKS = {
  python: {
    name: 'Python',
    icon: '🐍',
    description: 'Python Programming Language',
    versions: [
      {
        version: '3.11',
        latest: true,
        links: {
          windows_64: 'https://www.python.org/downloads/release/python-3112/',
          windows_32: 'https://www.python.org/downloads/release/python-3112/',
          macos_intel: 'https://www.python.org/downloads/release/python-3112/',
          macos_arm64: 'https://www.python.org/downloads/release/python-3112/',
          linux: 'https://docs.python.org/3.11/using/unix.html',
        },
        guide: 'https://docs.python.org/3.11/using/index.html',
        installGuide: `
          Windows:
          1. Download installer from link
          2. Run installer
          3. Check "Add Python to PATH"
          4. Click Install Now
          
          Linux/Mac:
          1. Use package manager
          2. sudo apt install python3.11 (Ubuntu/Debian)
          3. brew install python@3.11 (Mac)
        `
      },
      {
        version: '3.10',
        latest: false,
        links: {
          windows_64: 'https://www.python.org/downloads/release/python-3108/',
          windows_32: 'https://www.python.org/downloads/release/python-3108/',
          macos_intel: 'https://www.python.org/downloads/release/python-3108/',
          macos_arm64: 'https://www.python.org/downloads/release/python-3108/',
          linux: 'https://docs.python.org/3.10/using/unix.html',
        }
      }
    ]
  },

  nodejs: {
    name: 'Node.js',
    icon: '⚙️',
    description: 'JavaScript Runtime',
    versions: [
      {
        version: '20.x LTS',
        latest: true,
        links: {
          windows_64: 'https://nodejs.org/en/download/',
          windows_32: 'https://nodejs.org/en/download/',
          macos_intel: 'https://nodejs.org/en/download/',
          macos_arm64: 'https://nodejs.org/en/download/',
          linux: 'https://nodejs.org/en/download/package-manager/',
        },
        guide: 'https://nodejs.org/en/docs/',
        installGuide: `
          Windows:
          1. Download .msi installer
          2. Run and follow wizard
          3. npm will auto-install
          
          Linux/Mac:
          1. sudo apt install nodejs npm (Ubuntu)
          2. brew install node (Mac)
        `
      }
    ]
  },

  git: {
    name: 'Git',
    icon: '📦',
    description: 'Version Control System',
    versions: [
      {
        version: 'Latest',
        latest: true,
        links: {
          windows_64: 'https://git-scm.com/download/win',
          windows_32: 'https://git-scm.com/download/win',
          macos_intel: 'https://git-scm.com/download/mac',
          macos_arm64: 'https://git-scm.com/download/mac',
          linux: 'https://git-scm.com/download/linux',
        },
        guide: 'https://git-scm.com/doc',
        installGuide: `
          Windows:
          1. Download exe from link
          2. Run installer
          3. Choose installation options
          
          Linux: sudo apt install git
          Mac: brew install git
        `
      }
    ]
  },

  docker: {
    name: 'Docker',
    icon: '🐳',
    description: 'Container Platform',
    versions: [
      {
        version: 'Latest',
        latest: true,
        links: {
          windows_64: 'https://www.docker.com/products/docker-desktop',
          windows_32: 'https://docs.docker.com/docker-for-windows/install/',
          macos_intel: 'https://www.docker.com/products/docker-desktop',
          macos_arm64: 'https://www.docker.com/products/docker-desktop',
          linux: 'https://docs.docker.com/engine/install/',
        },
        guide: 'https://docs.docker.com/',
        installGuide: `
          Windows/Mac:
          1. Download Docker Desktop
          2. Run installer
          3. Follow setup wizard
          4. Restart computer
          
          Linux:
          1. curl -fsSL https://get.docker.com -o get-docker.sh
          2. sudo sh get-docker.sh
        `
      }
    ]
  },

  vscode: {
    name: 'Visual Studio Code',
    icon: '💻',
    description: 'Code Editor',
    versions: [
      {
        version: 'Latest',
        latest: true,
        links: {
          windows_64: 'https://code.visualstudio.com/Download',
          windows_32: 'https://code.visualstudio.com/Download',
          macos_intel: 'https://code.visualstudio.com/Download',
          macos_arm64: 'https://code.visualstudio.com/Download',
          linux: 'https://code.visualstudio.com/Download',
        },
        guide: 'https://code.visualstudio.com/docs',
        installGuide: `
          Windows:
          1. Download .exe installer
          2. Run and install
          
          Mac: brew install visual-studio-code
          
          Linux: 
          1. Download .deb or .rpm
          2. Install with package manager
        `
      }
    ]
  },

  mongodb: {
    name: 'MongoDB',
    icon: '🍃',
    description: 'NoSQL Database',
    versions: [
      {
        version: '7.0',
        latest: true,
        links: {
          windows_64: 'https://www.mongodb.com/try/download/community',
          windows_32: 'https://www.mongodb.com/try/download/community',
          macos_intel: 'https://www.mongodb.com/try/download/community',
          macos_arm64: 'https://www.mongodb.com/try/download/community',
          linux: 'https://docs.mongodb.com/manual/administration/install-on-linux/',
        },
        guide: 'https://docs.mongodb.com/manual/'
      }
    ]
  },

  postgresql: {
    name: 'PostgreSQL',
    icon: '🐘',
    description: 'Relational Database',
    versions: [
      {
        version: '16',
        latest: true,
        links: {
          windows_64: 'https://www.postgresql.org/download/windows/',
          windows_32: 'https://www.postgresql.org/download/windows/',
          macos_intel: 'https://www.postgresql.org/download/macosx/',
          macos_arm64: 'https://www.postgresql.org/download/macosx/',
          linux: 'https://www.postgresql.org/download/linux/',
        },
        guide: 'https://www.postgresql.org/docs/'
      }
    ]
  },

  redis: {
    name: 'Redis',
    icon: '⚡',
    description: 'In-Memory Cache',
    versions: [
      {
        version: 'Latest',
        latest: true,
        links: {
          windows_64: 'https://github.com/microsoftarchive/redis/releases',
          windows_32: 'https://github.com/microsoftarchive/redis/releases',
          macos_intel: 'https://redis.io/download',
          macos_arm64: 'https://redis.io/download',
          linux: 'https://redis.io/download',
        },
        guide: 'https://redis.io/documentation'
      }
    ]
  },

  ollama: {
    name: 'Ollama',
    icon: '🤖',
    description: 'Local LLM Runtime',
    versions: [
      {
        version: 'Latest',
        latest: true,
        links: {
          windows_64: 'https://ollama.ai/download',
          windows_32: 'https://ollama.ai/download',
          macos_intel: 'https://ollama.ai/download',
          macos_arm64: 'https://ollama.ai/download',
          linux: 'https://ollama.ai/download',
        },
        guide: 'https://github.com/ollama/ollama',
        installGuide: `
          All Platforms:
          1. Visit https://ollama.ai/download
          2. Download for your OS
          3. Run installer
          4. ollama serve (starts Ollama)
          5. ollama pull llama2 (download a model)
        `
      }
    ]
  }
};

// ============================================================
// HELPER FUNCTIONS
// ============================================================

/**
 * Detect user's operating system
 */
function detectOS() {
  const platform = os.platform();
  const arch = os.arch();

  let osType = 'linux';
  let bits = '64';

  if (platform === 'win32') {
    osType = 'windows';
    bits = arch === 'x64' ? '64' : '32';
  } else if (platform === 'darwin') {
    osType = 'macos';
    bits = arch === 'arm64' ? 'arm64' : 'intel';
  }

  return {
    platform: osType,
    arch: arch,
    bits: bits,
    display: `${osType.toUpperCase()} (${bits}-bit)`
  };
}

/**
 * Get link key based on OS detection
 */
function getLinkKey(osInfo) {
  if (osInfo.platform === 'windows') {
    return osInfo.bits === '64' ? 'windows_64' : 'windows_32';
  } else if (osInfo.platform === 'macos') {
    return osInfo.arch === 'arm64' ? 'macos_arm64' : 'macos_intel';
  }
  return 'linux';
}

/**
 * Format links response
 */
function formatLinkResponse(software, version, userOS) {
  const linkKey = getLinkKey(userOS);
  const downloadLink = version.links[linkKey];
  
  return {
    success: true,
    software: software.name,
    icon: software.icon,
    version: version.version,
    userOS: userOS.display,
    downloadLink: downloadLink,
    guide: version.guide,
    installGuide: version.installGuide,
    timestamp: new Date().toISOString()
  };
}

// ============================================================
// API ROUTES
// ============================================================

/**
 * Get list of all available software
 */
router.get('/list', (req, res) => {
  try {
    const softwareList = Object.entries(DOWNLOAD_LINKS).map(([key, value]) => ({
      id: key,
      name: value.name,
      icon: value.icon,
      description: value.description,
      versions: value.versions.map(v => ({ version: v.version, latest: v.latest }))
    }));

    res.json({
      success: true,
      count: softwareList.length,
      software: softwareList
    });
  } catch (error) {
    logger.error('Error listing software:', error);
    res.status(500).json({ success: false, message: error.message });
  }
});

/**
 * Get download link for specific software
 * Query params: software=python&version=3.11
 */
router.get('/download/:software', (req, res) => {
  try {
    const { software } = req.params;
    const { version } = req.query;

    // Get software info
    const softwareInfo = DOWNLOAD_LINKS[software.toLowerCase()];

    if (!softwareInfo) {
      return res.status(404).json({
        success: false,
        message: `Software '${software}' not found`
      });
    }

    // Get OS info
    const userOS = detectOS();

    // Find version
    let targetVersion = softwareInfo.versions.find(v => v.version === version);
    if (!targetVersion) {
      targetVersion = softwareInfo.versions.find(v => v.latest);
    }

    if (!targetVersion) {
      return res.status(404).json({
        success: false,
        message: 'Version not found'
      });
    }

    const response = formatLinkResponse(softwareInfo, targetVersion, userOS);

    logger.info(`Download link provided for ${software} ${targetVersion.version}`);
    res.json(response);

  } catch (error) {
    logger.error('Error fetching download link:', error);
    res.status(500).json({ success: false, message: error.message });
  }
});

/**
 * Get all versions of a software
 */
router.get('/versions/:software', (req, res) => {
  try {
    const { software } = req.params;
    const softwareInfo = DOWNLOAD_LINKS[software.toLowerCase()];

    if (!softwareInfo) {
      return res.status(404).json({
        success: false,
        message: `Software '${software}' not found`
      });
    }

    const userOS = detectOS();
    const linkKey = getLinkKey(userOS);

    const versions = softwareInfo.versions.map(v => ({
      version: v.version,
      latest: v.latest,
      downloadLink: v.links[linkKey],
      guide: v.guide
    }));

    res.json({
      success: true,
      software: softwareInfo.name,
      icon: softwareInfo.icon,
      description: softwareInfo.description,
      userOS: userOS.display,
      versions: versions
    });

  } catch (error) {
    logger.error('Error fetching versions:', error);
    res.status(500).json({ success: false, message: error.message });
  }
});

/**
 * Get system info
 */
router.get('/system-info', (req, res) => {
  try {
    const osInfo = detectOS();

    res.json({
      success: true,
      system: {
        platform: osInfo.platform,
        architecture: osInfo.arch,
        bits: osInfo.bits,
        display: osInfo.display,
        nodeVersion: process.version,
        uptimeSeconds: process.uptime()
      }
    });
  } catch (error) {
    logger.error('Error fetching system info:', error);
    res.status(500).json({ success: false, message: error.message });
  }
});

/**
 * Search software by name or keyword
 */
router.post('/search', (req, res) => {
  try {
    const { query } = req.body;

    if (!query) {
      return res.status(400).json({
        success: false,
        message: 'Query is required'
      });
    }

    const searchTerm = query.toLowerCase();
    const results = Object.entries(DOWNLOAD_LINKS)
      .filter(([key, value]) => 
        key.includes(searchTerm) || 
        value.name.toLowerCase().includes(searchTerm) ||
        value.description.toLowerCase().includes(searchTerm)
      )
      .map(([key, value]) => ({
        id: key,
        name: value.name,
        icon: value.icon,
        description: value.description,
        versions: value.versions.map(v => ({ version: v.version, latest: v.latest }))
      }));

    res.json({
      success: true,
      query: query,
      resultsCount: results.count,
      results: results
    });

  } catch (error) {
    logger.error('Error searching software:', error);
    res.status(500).json({ success: false, message: error.message });
  }
});

/**
 * Get recommended setup (all essential tools)
 */
router.get('/recommended-setup', (req, res) => {
  try {
    const userOS = detectOS();
    const linkKey = getLinkKey(userOS);

    const recommended = [];

    // Add recommended software
    const essentialSoftware = ['nodejs', 'python', 'git', 'vscode'];

    essentialSoftware.forEach(softKey => {
      const software = DOWNLOAD_LINKS[softKey];
      const latestVersion = software.versions.find(v => v.latest);
      
      if (latestVersion) {
        recommended.push({
          name: software.name,
          icon: software.icon,
          description: software.description,
          version: latestVersion.version,
          downloadLink: latestVersion.links[linkKey],
          guide: latestVersion.guide,
          installGuide: latestVersion.installGuide
        });
      }
    });

    res.json({
      success: true,
      userOS: userOS.display,
      softwareCount: recommended.length,
      message: 'Complete developer setup for your system',
      recommended: recommended
    });

  } catch (error) {
    logger.error('Error getting recommended setup:', error);
    res.status(500).json({ success: false, message: error.message });
  }
});

module.exports = router;
