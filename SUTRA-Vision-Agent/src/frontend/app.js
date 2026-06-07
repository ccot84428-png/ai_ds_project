// API Configuration
const API_BASE = 'http://localhost:8000/api';

// Utility Functions
function showToast(message, type = 'info') {
    const toast = document.getElementById('toast');
    toast.textContent = message;
    toast.className = `toast show ${type}`;
    setTimeout(() => {
        toast.classList.remove('show');
    }, 3000);
}

function goToTab(tabName) {
    // Remove active from all tabs and contents
    document.querySelectorAll('.tab-btn').forEach(btn => {
        btn.classList.remove('active');
    });
    document.querySelectorAll('.tab-content').forEach(content => {
        content.classList.remove('active');
    });

    // Add active to selected tab
    document.querySelector(`[data-tab="${tabName}"]`).classList.add('active');
    document.getElementById(tabName).classList.add('active');
}

function closeModal(modalId) {
    document.getElementById(modalId).classList.add('hidden');
}

// Detect System
async function detectSystem() {
    try {
        showToast('Detecting system...', 'info');
        const response = await fetch(`${API_BASE}/system/detect`);
        const data = await response.json();

        // Update system status
        const statusDiv = document.getElementById('systemStatus');
        statusDiv.innerHTML = `
            <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 15px;">
                <div class="detail-item">
                    <span class="detail-label">OS</span>
                    <span class="detail-value">${data.os} ${data.os_version}</span>
                </div>
                <div class="detail-item">
                    <span class="detail-label">Architecture</span>
                    <span class="detail-value">${data.architecture}</span>
                </div>
                <div class="detail-item">
                    <span class="detail-label">Bits</span>
                    <span class="detail-value">${data.is_64bit ? '64-bit' : '32-bit'}</span>
                </div>
                <div class="detail-item">
                    <span class="detail-label">Python</span>
                    <span class="detail-value">${data.python_version}</span>
                </div>
                <div class="detail-item">
                    <span class="detail-label">Processor</span>
                    <span class="detail-value">${data.processor}</span>
                </div>
                <div class="detail-item">
                    <span class="detail-label">RAM</span>
                    <span class="detail-value">${data.ram_gb.toFixed(1)} GB</span>
                </div>
            </div>
        `;
        
        showToast('System detected!', 'success');
    } catch (error) {
        console.error('Error detecting system:', error);
        showToast('Failed to detect system', 'error');
    }
}

// Load Tools List
async function loadTools() {
    try {
        const response = await fetch(`${API_BASE}/tools`);
        const data = await response.json();

        const toolsList = document.getElementById('toolsList');
        toolsList.innerHTML = '';

        // Populate download tool select
        const downloadTool = document.getElementById('downloadTool');
        downloadTool.innerHTML = '<option value="">-- Select Tool --</option>';

        data.tools.forEach(tool => {
            // Add to tools grid
            const toolCard = document.createElement('div');
            toolCard.className = 'tool-card';
            toolCard.innerHTML = `
                <h3>${tool.name}</h3>
                <p class="version">v${tool.latest_version}</p>
                <small style="color: var(--text-tertiary);">Latest: ${tool.latest_version}</small>
                <div class="actions">
                    <button class="btn btn-primary" onclick="downloadTool('${tool.name}')">⬇️ Download</button>
                    <button class="btn btn-secondary" onclick="showToolDetails('${tool.name}')">ℹ️ Info</button>
                </div>
            `;
            toolsList.appendChild(toolCard);

            // Add to download select
            const option = document.createElement('option');
            option.value = tool.name;
            option.textContent = tool.name;
            downloadTool.appendChild(option);
        });
    } catch (error) {
        console.error('Error loading tools:', error);
        showToast('Failed to load tools', 'error');
    }
}

// Show Tool Details
async function showToolDetails(toolName) {
    try {
        const response = await fetch(`${API_BASE}/tools/${toolName}`);
        const data = await response.json();

        const modal = document.getElementById('systemModal');
        const details = document.getElementById('systemDetails');
        
        details.innerHTML = `
            <h3>${toolName}</h3>
            <div class="detail-item">
                <span class="detail-label">Latest</span>
                <span class="detail-value">${data.latest_version}</span>
            </div>
            <div class="detail-item">
                <span class="detail-label">Recommended</span>
                <span class="detail-value">${data.recommended}</span>
            </div>
            <div class="detail-item">
                <span class="detail-label">Available Versions</span>
                <span class="detail-value">${data.available_versions.join(', ')}</span>
            </div>
            <div style="margin-top: 15px; padding: 15px; background: var(--dark-bg); border-radius: 6px;">
                <p><strong>Notes:</strong></p>
                <p>${data.notes}</p>
            </div>
        `;
        
        modal.classList.remove('hidden');
    } catch (error) {
        console.error('Error fetching tool details:', error);
        showToast('Failed to load tool details', 'error');
    }
}

// Update Download Versions
async function updateDownloadVersions() {
    const toolName = document.getElementById('downloadTool').value;
    if (!toolName) return;

    try {
        const response = await fetch(`${API_BASE}/tools/${toolName}`);
        const data = await response.json();

        const versionSelect = document.getElementById('downloadVersion');
        versionSelect.innerHTML = '<option value="">Latest</option>';
        
        data.available_versions.slice(0, 5).forEach(version => {
            const option = document.createElement('option');
            option.value = version;
            option.textContent = version;
            versionSelect.appendChild(option);
        });
    } catch (error) {
        console.error('Error updating versions:', error);
    }
}

// Start Download
async function startDownload() {
    const toolName = document.getElementById('downloadTool').value;
    const version = document.getElementById('downloadVersion').value;

    if (!toolName) {
        showToast('Please select a tool', 'error');
        return;
    }

    try {
        const params = new URLSearchParams({
            tool_name: toolName,
            ...(version && { version })
        });

        const response = await fetch(`${API_BASE}/download/start?${params}`);
        const data = await response.json();

        showToast(`Download started: ${toolName}`, 'success');

        // Add to history
        const historyList = document.getElementById('historyList');
        const historyItem = document.createElement('div');
        historyItem.className = 'history-item';
        historyItem.innerHTML = `
            <div>
                <div class="history-item-name">${toolName}</div>
                <div class="history-item-time">${new Date().toLocaleTimeString()}</div>
            </div>
            <span class="status-badge success">Downloading</span>
        `;
        historyList.insertBefore(historyItem, historyList.firstChild);

        // Show progress
        document.getElementById('downloadProgress').classList.remove('hidden');
        simulateDownloadProgress();
    } catch (error) {
        console.error('Error starting download:', error);
        showToast('Failed to start download', 'error');
    }
}

// Simulate Download Progress
function simulateDownloadProgress() {
    let progress = 0;
    const interval = setInterval(() => {
        progress += Math.random() * 15;
        if (progress > 100) progress = 100;

        document.getElementById('progressFill').style.width = progress + '%';
        document.getElementById('downloadStatus').textContent = 
            `Downloading... ${Math.round(progress)}%`;

        if (progress === 100) {
            clearInterval(interval);
            showToast('Download complete!', 'success');
            setTimeout(() => {
                document.getElementById('downloadProgress').classList.add('hidden');
            }, 2000);
        }
    }, 500);
}

// Download Tool Direct
function downloadTool(toolName) {
    document.getElementById('downloadTool').value = toolName;
    updateDownloadVersions();
    goToTab('download');
    showToast(`Selected: ${toolName}`, 'info');
}

// Select Setup
function selectSetup(useCase) {
    goToTab('setup');
    document.getElementById('selectedSetup').classList.remove('hidden');
    
    // Load recommendation
    fetch(`${API_BASE}/setup/recommend?use_case=${useCase}`)
        .then(res => res.json())
        .then(data => {
            const toolsList = document.getElementById('setupToolsList');
            toolsList.innerHTML = '';
            
            Object.entries(data.recommended_tools).forEach(([tool, version]) => {
                const item = document.createElement('div');
                item.className = 'setup-tool-item';
                item.innerHTML = `
                    <div>
                        <strong>${tool}</strong>
                        <br>
                        <small style="color: var(--text-tertiary);">${version}</small>
                    </div>
                    <button class="remove" onclick="this.parentElement.remove()">✕</button>
                `;
                toolsList.appendChild(item);
            });
        });
}

// Start Setup
function startSetup() {
    showToast('Setup process started...', 'info');
    // Implementation for actual setup
}

// Check Status
async function checkStatus() {
    try {
        const response = await fetch(`${API_BASE}/system/analysis`);
        const data = await response.json();

        const statusList = document.getElementById('statusList');
        statusList.innerHTML = '';

        Object.entries(data.installed_tools).forEach(([tool, version]) => {
            const statusItem = document.createElement('div');
            
            let statusClass = 'installed';
            let statusText = '✓ Installed';
            
            if (!version) {
                statusClass = 'missing';
                statusText = '✗ Missing';
            }

            statusItem.className = `status-item ${statusClass}`;
            statusItem.innerHTML = `
                <div class="status-item-info">
                    <h4>${tool}</h4>
                    <div class="status-item-version">${version || 'Not installed'}</div>
                </div>
                <span class="status-badge ${statusClass === 'installed' ? 'success' : 'danger'}">${statusText}</span>
            `;
            statusList.appendChild(statusItem);
        });
    } catch (error) {
        console.error('Error checking status:', error);
        showToast('Failed to check status', 'error');
    }
}

// Tab Navigation
document.querySelectorAll('.tab-btn').forEach(btn => {
    btn.addEventListener('click', (e) => {
        goToTab(e.target.dataset.tab);
        
        // Load data based on tab
        if (e.target.dataset.tab === 'tools') {
            loadTools();
        }
    });
});

// System Button
document.getElementById('systemBtn').addEventListener('click', () => {
    detectSystem();
    document.getElementById('systemModal').classList.remove('hidden');
});

// Theme Toggle
document.getElementById('themeBtn').addEventListener('click', function() {
    document.body.style.filter = document.body.style.filter === 'invert(1)' ? 'none' : 'invert(1)';
    this.textContent = this.textContent === '🌙' ? '☀️' : '🌙';
});

// Tool Search
document.getElementById('toolSearch').addEventListener('input', (e) => {
    const query = e.target.value.toLowerCase();
    document.querySelectorAll('.tool-card').forEach(card => {
        const toolName = card.querySelector('h3').textContent.toLowerCase();
        card.style.display = toolName.includes(query) ? 'block' : 'none';
    });
});

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    loadTools();
    showToast('Welcome to SUTRA Setup!', 'info');
});
