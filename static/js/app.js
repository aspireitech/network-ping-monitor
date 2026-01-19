// WebSocket connection
let socket;
let isMonitoring = false;
let serverData = new Map();

// DOM elements
const startBtn = document.getElementById('startBtn');
const stopBtn = document.getElementById('stopBtn');
const pingInterval = document.getElementById('pingInterval');
const addServerBtn = document.getElementById('addServerBtn');
const importFileBtn = document.getElementById('importFileBtn');
const exportBtn = document.getElementById('exportBtn');
const clearAllBtn = document.getElementById('clearAllBtn');
const fileInput = document.getElementById('fileInput');
const addServerModal = document.getElementById('addServerModal');
const closeModalBtn = document.getElementById('closeModalBtn');
const cancelAddBtn = document.getElementById('cancelAddBtn');
const saveServersBtn = document.getElementById('saveServersBtn');
const serverListInput = document.getElementById('serverListInput');
const serverListBody = document.getElementById('serverListBody');
const currentTime = document.getElementById('timeValue');
const totalServers = document.getElementById('totalServers');
const serversUp = document.getElementById('serversUp');
const serversDown = document.getElementById('serversDown');

// Email elements
const emailReportBtn = document.getElementById('emailReportBtn');
const emailConfigBtn = document.getElementById('emailConfigBtn');
const emailConfigModal = document.getElementById('emailConfigModal');
const closeEmailConfigBtn = document.getElementById('closeEmailConfigBtn');
const cancelEmailConfigBtn = document.getElementById('cancelEmailConfigBtn');
const saveEmailConfigBtn = document.getElementById('saveEmailConfigBtn');
const testEmailBtn = document.getElementById('testEmailBtn');
const smtpServer = document.getElementById('smtpServer');
const smtpPort = document.getElementById('smtpPort');
const senderEmail = document.getElementById('senderEmail');
const senderPassword = document.getElementById('senderPassword');
const recipientEmails = document.getElementById('recipientEmails');

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    initializeWebSocket();
    loadServers();
    updateCurrentTime();
    setInterval(updateCurrentTime, 1000);
    attachEventListeners();
});

// WebSocket initialization
function initializeWebSocket() {
    socket = io();
    
    socket.on('connect', () => {
        console.log('Connected to server');
        showNotification('Connected to monitoring server', 'success');
    });
    
    socket.on('disconnect', () => {
        console.log('Disconnected from server');
        showNotification('Disconnected from server', 'warning');
    });
    
    socket.on('ping_results', (data) => {
        updateServerStatus(data.results);
    });
    
    socket.on('time_update', (data) => {
        currentTime.textContent = data.time;
    });
}

// Event listeners
function attachEventListeners() {
    startBtn.addEventListener('click', startMonitoring);
    stopBtn.addEventListener('click', stopMonitoring);
    addServerBtn.addEventListener('click', openAddServerModal);
    closeModalBtn.addEventListener('click', closeAddServerModal);
    cancelAddBtn.addEventListener('click', closeAddServerModal);
    saveServersBtn.addEventListener('click', saveServers);
    importFileBtn.addEventListener('click', () => fileInput.click());
    fileInput.addEventListener('change', importFile);
    exportBtn.addEventListener('click', exportServers);
    clearAllBtn.addEventListener('click', confirmClearAll);
    
    // Email event listeners
    emailReportBtn.addEventListener('click', sendEmailReport);
    emailConfigBtn.addEventListener('click', openEmailConfigModal);
    closeEmailConfigBtn.addEventListener('click', closeEmailConfigModal);
    cancelEmailConfigBtn.addEventListener('click', closeEmailConfigModal);
    saveEmailConfigBtn.addEventListener('click', saveEmailConfig);
    testEmailBtn.addEventListener('click', sendTestEmail);
    
    // Close modal on outside click
    addServerModal.addEventListener('click', (e) => {
        if (e.target === addServerModal) {
            closeAddServerModal();
        }
    });
    
    emailConfigModal.addEventListener('click', (e) => {
        if (e.target === emailConfigModal) {
            closeEmailConfigModal();
        }
    });
}

// Monitoring controls
async function startMonitoring() {
    const interval = parseInt(pingInterval.value);
    
    try {
        const response = await fetch('/api/monitoring/start', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ interval })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            isMonitoring = true;
            startBtn.disabled = true;
            stopBtn.disabled = false;
            pingInterval.disabled = false;
            showNotification(`Monitoring started (${interval}s interval)`, 'success');
        } else {
            showNotification(data.error || 'Failed to start monitoring', 'error');
        }
    } catch (error) {
        showNotification('Error starting monitoring', 'error');
        console.error(error);
    }
}

async function stopMonitoring() {
    try {
        const response = await fetch('/api/monitoring/stop', {
            method: 'POST'
        });
        
        const data = await response.json();
        
        if (response.ok) {
            isMonitoring = false;
            startBtn.disabled = false;
            stopBtn.disabled = true;
            showNotification('Monitoring stopped', 'info');
        } else {
            showNotification(data.error || 'Failed to stop monitoring', 'error');
        }
    } catch (error) {
        showNotification('Error stopping monitoring', 'error');
        console.error(error);
    }
}

// Server management
async function loadServers() {
    try {
        const response = await fetch('/api/servers');
        const data = await response.json();
        
        if (response.ok) {
            renderServerList(data.servers);
            updateStatistics();
        }
    } catch (error) {
        console.error('Error loading servers:', error);
    }
}

function renderServerList(servers) {
    if (!servers || servers.length === 0) {
        serverListBody.innerHTML = `
            <div class="empty-state">
                <p>No servers added yet. Click "Add Servers" to get started.</p>
            </div>
        `;
        return;
    }
    
    serverListBody.innerHTML = '';
    
    servers.forEach(server => {
        const existingData = serverData.get(server.id);
        const status = existingData?.status || 'pending';
        const responseTime = existingData?.response_time;
        const downtime = existingData?.down_duration || 0;
        
        const row = createServerRow(server, status, responseTime, downtime);
        serverListBody.appendChild(row);
    });
}

function createServerRow(server, status, responseTime, downtime) {
    const row = document.createElement('div');
    row.className = 'server-row';
    row.dataset.serverId = server.id;
    
    // Status
    const statusTd = document.createElement('div');
    statusTd.className = 'td';
    statusTd.dataset.label = 'Status';
    statusTd.innerHTML = `
        <span class="status-badge status-${status}">
            <span class="status-indicator"></span>
            ${status.toUpperCase()}
        </span>
    `;
    
    // Name
    const nameTd = document.createElement('div');
    nameTd.className = 'td';
    nameTd.dataset.label = 'Name';
    nameTd.textContent = server.name;
    
    // Host
    const hostTd = document.createElement('div');
    hostTd.className = 'td';
    hostTd.dataset.label = 'Host/IP';
    hostTd.textContent = server.host;
    
    // Response Time
    const responseTd = document.createElement('div');
    responseTd.className = 'td';
    responseTd.dataset.label = 'Response Time';
    if (responseTime !== null && responseTime !== undefined) {
        const timeClass = responseTime < 50 ? 'response-fast' : 
                         responseTime < 150 ? 'response-medium' : 'response-slow';
        responseTd.innerHTML = `<span class="response-time ${timeClass}">${responseTime} ms</span>`;
    } else {
        responseTd.textContent = status === 'down' ? 'N/A' : '--';
    }
    
    // Downtime
    const downtimeTd = document.createElement('div');
    downtimeTd.className = 'td';
    downtimeTd.dataset.label = 'Downtime';
    if (downtime > 0) {
        downtimeTd.innerHTML = `<span class="downtime">${formatDowntime(downtime)}</span>`;
    } else {
        downtimeTd.textContent = '--';
    }
    
    // Actions
    const actionsTd = document.createElement('div');
    actionsTd.className = 'td';
    actionsTd.dataset.label = 'Actions';
    const deleteBtn = document.createElement('button');
    deleteBtn.className = 'btn btn-danger btn-small';
    deleteBtn.textContent = '🗑';
    deleteBtn.title = 'Delete server';
    deleteBtn.onclick = () => deleteServer(server.id);
    actionsTd.appendChild(deleteBtn);
    
    row.appendChild(statusTd);
    row.appendChild(nameTd);
    row.appendChild(hostTd);
    row.appendChild(responseTd);
    row.appendChild(downtimeTd);
    row.appendChild(actionsTd);
    
    return row;
}

function updateServerStatus(results) {
    results.forEach(result => {
        serverData.set(result.id, result);
        
        const row = document.querySelector(`.server-row[data-server-id="${result.id}"]`);
        if (row) {
            updateServerRow(row, result);
        }
    });
    
    updateStatistics();
}

function updateServerRow(row, result) {
    const status = result.status;
    const responseTime = result.response_time;
    const downtime = result.down_duration || 0;
    
    // Update status
    const statusTd = row.children[0];
    statusTd.innerHTML = `
        <span class="status-badge status-${status}">
            <span class="status-indicator"></span>
            ${status.toUpperCase()}
        </span>
    `;
    
    // Update response time
    const responseTd = row.children[3];
    if (responseTime !== null && responseTime !== undefined) {
        const timeClass = responseTime < 50 ? 'response-fast' : 
                         responseTime < 150 ? 'response-medium' : 'response-slow';
        responseTd.innerHTML = `<span class="response-time ${timeClass}">${responseTime} ms</span>`;
    } else {
        responseTd.textContent = status === 'down' ? 'N/A' : '--';
    }
    
    // Update downtime
    const downtimeTd = row.children[4];
    if (downtime > 0) {
        downtimeTd.innerHTML = `<span class="downtime">${formatDowntime(downtime)}</span>`;
    } else {
        downtimeTd.textContent = '--';
    }
}

function updateStatistics() {
    let total = 0;
    let up = 0;
    let down = 0;
    
    serverData.forEach(server => {
        total++;
        if (server.status === 'up') up++;
        if (server.status === 'down') down++;
    });
    
    totalServers.textContent = total;
    serversUp.textContent = up;
    serversDown.textContent = down;
}

// Modal functions
function openAddServerModal() {
    addServerModal.style.display = 'flex';
    serverListInput.focus();
}

function closeAddServerModal() {
    addServerModal.style.display = 'none';
    serverListInput.value = '';
}

async function saveServers() {
    const input = serverListInput.value.trim();
    
    if (!input) {
        showNotification('Please enter at least one server', 'warning');
        return;
    }
    
    const lines = input.split('\n').filter(line => line.trim());
    const servers = [];
    
    lines.forEach(line => {
        line = line.trim();
        if (!line || line.startsWith('#')) return;
        
        const parts = line.split(',').map(p => p.trim());
        if (parts.length >= 2) {
            servers.push({ name: parts[0], host: parts[1] });
        } else {
            servers.push({ name: parts[0], host: parts[0] });
        }
    });
    
    if (servers.length === 0) {
        showNotification('No valid servers found', 'warning');
        return;
    }
    
    try {
        const response = await fetch('/api/servers', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ servers })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            showNotification(data.message, 'success');
            closeAddServerModal();
            loadServers();
        } else {
            showNotification(data.error || 'Failed to add servers', 'error');
        }
    } catch (error) {
        showNotification('Error adding servers', 'error');
        console.error(error);
    }
}

async function deleteServer(serverId) {
    if (!confirm('Are you sure you want to delete this server?')) {
        return;
    }
    
    try {
        const response = await fetch(`/api/servers/${serverId}`, {
            method: 'DELETE'
        });
        
        const data = await response.json();
        
        if (response.ok) {
            showNotification(data.message, 'success');
            serverData.delete(serverId);
            loadServers();
        } else {
            showNotification(data.error || 'Failed to delete server', 'error');
        }
    } catch (error) {
        showNotification('Error deleting server', 'error');
        console.error(error);
    }
}

async function confirmClearAll() {
    if (!confirm('Are you sure you want to clear ALL servers? This cannot be undone.')) {
        return;
    }
    
    try {
        const response = await fetch('/api/servers/clear', {
            method: 'DELETE'
        });
        
        const data = await response.json();
        
        if (response.ok) {
            showNotification(data.message, 'success');
            serverData.clear();
            loadServers();
        } else {
            showNotification(data.error || 'Failed to clear servers', 'error');
        }
    } catch (error) {
        showNotification('Error clearing servers', 'error');
        console.error(error);
    }
}

// File import/export
async function importFile(event) {
    const file = event.target.files[0];
    if (!file) return;
    
    const formData = new FormData();
    formData.append('file', file);
    
    try {
        const response = await fetch('/api/servers/import', {
            method: 'POST',
            body: formData
        });
        
        const data = await response.json();
        
        if (response.ok) {
            showNotification(data.message, 'success');
            loadServers();
        } else {
            showNotification(data.error || 'Failed to import file', 'error');
        }
    } catch (error) {
        showNotification('Error importing file', 'error');
        console.error(error);
    }
    
    // Reset file input
    fileInput.value = '';
}

async function exportServers() {
    try {
        const response = await fetch('/api/servers');
        const data = await response.json();
        
        if (!response.ok || !data.servers || data.servers.length === 0) {
            showNotification('No servers to export', 'warning');
            return;
        }
        
        // Create CSV content
        let csv = 'Name,Host/IP\n';
        data.servers.forEach(server => {
            csv += `${server.name},${server.host}\n`;
        });
        
        // Download file
        const blob = new Blob([csv], { type: 'text/csv' });
        const url = window.URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = `ping-monitor-servers-${new Date().toISOString().split('T')[0]}.csv`;
        a.click();
        window.URL.revokeObjectURL(url);
        
        showNotification('Servers exported successfully', 'success');
    } catch (error) {
        showNotification('Error exporting servers', 'error');
        console.error(error);
    }
}

// Utility functions
function updateCurrentTime() {
    const now = new Date();
    const formatted = now.toLocaleString('en-US', {
        year: 'numeric',
        month: '2-digit',
        day: '2-digit',
        hour: '2-digit',
        minute: '2-digit',
        second: '2-digit',
        hour12: false
    });
    currentTime.textContent = formatted;
}

function formatDowntime(seconds) {
    if (seconds < 60) {
        return `${Math.floor(seconds)}s`;
    } else if (seconds < 3600) {
        const minutes = Math.floor(seconds / 60);
        const secs = Math.floor(seconds % 60);
        return `${minutes}m ${secs}s`;
    } else {
        const hours = Math.floor(seconds / 3600);
        const minutes = Math.floor((seconds % 3600) / 60);
        return `${hours}h ${minutes}m`;
    }
}

function showNotification(message, type = 'info') {
    // Simple console notification - you can enhance this with a toast library
    console.log(`[${type.toUpperCase()}] ${message}`);
    
    // You could add a toast notification library here
    // For now, we'll use browser alerts for errors
    if (type === 'error') {
        alert(message);
    }
}

// Email functions
async function openEmailConfigModal() {
    // Load current configuration
    try {
        const response = await fetch('/api/email/config');
        const config = await response.json();
        
        if (response.ok) {
            smtpServer.value = config.smtp_server || 'smtp.gmail.com';
            smtpPort.value = config.smtp_port || 587;
            senderEmail.value = config.sender_email || '';
            senderPassword.value = ''; // Don't populate password
            recipientEmails.value = (config.recipient_emails || []).join('\n');
        }
    } catch (error) {
        console.error('Error loading email config:', error);
    }
    
    emailConfigModal.style.display = 'flex';
}

function closeEmailConfigModal() {
    emailConfigModal.style.display = 'none';
}

async function saveEmailConfig() {
    const config = {
        smtp_server: smtpServer.value.trim(),
        smtp_port: parseInt(smtpPort.value) || 587,
        sender_email: senderEmail.value.trim(),
        sender_password: senderPassword.value,
        recipient_emails: recipientEmails.value.split('\n')
            .map(e => e.trim())
            .filter(e => e)
    };
    
    if (!config.sender_email) {
        showNotification('Please enter sender email', 'error');
        return;
    }
    
    if (config.recipient_emails.length === 0) {
        showNotification('Please enter at least one recipient email', 'error');
        return;
    }
    
    try {
        const response = await fetch('/api/email/config', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(config)
        });
        
        const data = await response.json();
        
        if (response.ok) {
            showNotification(data.message, 'success');
            closeEmailConfigModal();
        } else {
            showNotification(data.error || 'Failed to save configuration', 'error');
        }
    } catch (error) {
        showNotification('Error saving configuration', 'error');
        console.error(error);
    }
}

async function sendTestEmail() {
    // Save config first
    await saveEmailConfig();
    
    try {
        const response = await fetch('/api/email/test', {
            method: 'POST'
        });
        
        const data = await response.json();
        
        if (response.ok) {
            alert('✅ ' + data.message);
        } else {
            alert('❌ ' + (data.error || 'Failed to send test email'));
        }
    } catch (error) {
        alert('❌ Error sending test email: ' + error.message);
    }
}

async function sendEmailReport() {
    if (!confirm('Send email report with current server status?')) {
        return;
    }
    
    emailReportBtn.disabled = true;
    emailReportBtn.textContent = '📧 Sending...';
    
    try {
        const response = await fetch('/api/email/send-report', {
            method: 'POST'
        });
        
        const data = await response.json();
        
        if (response.ok) {
            alert('✅ ' + data.message);
        } else {
            alert('❌ ' + (data.error || 'Failed to send report'));
        }
    } catch (error) {
        alert('❌ Error sending report: ' + error.message);
    } finally {
        emailReportBtn.disabled = false;
        emailReportBtn.textContent = '📧 Send Email Report';
    }
}
