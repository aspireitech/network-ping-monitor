# 🌐 Network Ping Monitor

A powerful, cross-platform network monitoring tool that allows you to monitor thousands of servers/hosts with real-time status updates through a modern web interface.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.7+](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![Flask](https://img.shields.io/badge/flask-3.0.0-green.svg)](https://flask.palletsprojects.com/)

---

## 💖 Support This Project

If you find this tool useful, please consider supporting its development:

[![Buy Me A Coffee](https://img.shields.io/badge/Buy%20Me%20A%20Coffee-Support-orange?style=for-the-badge&logo=buy-me-a-coffee)](https://www.buymeacoffee.com/yourusername)
[![PayPal](https://img.shields.io/badge/PayPal-Donate-blue?style=for-the-badge&logo=paypal)](https://paypal.me/yourusername)
[![GitHub Sponsors](https://img.shields.io/badge/GitHub-Sponsor-pink?style=for-the-badge&logo=github)](https://github.com/sponsors/yourusername)

Your support helps me:
- 🚀 Add new features
- 🐛 Fix bugs faster
- 📚 Improve documentation
- 💡 Develop advanced monitoring capabilities

---

## ✨ Features

- **🚀 Scalable**: Monitor up to 1000+ nodes simultaneously
- **⚡ Real-time Updates**: WebSocket-based live status updates
- **🎨 Modern UI**: Clean, responsive web interface accessible from any browser
- **📊 Visual Status**: Color-coded status (Green = Up, Red = Down)
- **⏱️ Downtime Tracking**: Automatic tracking of how long each server has been down
- **🔄 Configurable Intervals**: Ping every 1, 5, 10, 30, or 60 seconds
- **💾 Persistent Storage**: Server lists saved in SQLite database
- **📝 Multiple Input Methods**:
  - Manual entry via web interface
  - Import from CSV files
  - Import from TXT files
  - Paste large lists directly
- **📤 Export Capability**: Export your server list to CSV
- **📧 Email Reports**: Send colorful HTML email reports with current status
- **🌍 Cross-Platform**: Works on Windows, Linux, and macOS
- **⚙️ Concurrent Pinging**: Efficient multi-threaded ping operations
- **📈 Response Time Display**: Shows ping latency in milliseconds
- **🎯 No Admin Required**: Works without administrator privileges

## 📸 Screenshots

### Main Dashboard
![Dashboard](docs/screenshots/dashboard.png)
*Real-time monitoring dashboard with live status updates*

### Server Management
![Server Management](docs/screenshots/server-management.png)
*Easy server addition via paste, import, or manual entry*

### Email Report
![Email Report](docs/screenshots/email-report.png)
*Beautiful HTML email reports with color-coded status*

## 📋 Requirements

- Python 3.7 or higher
- Network access to target hosts
- Administrator/root privileges (recommended for ICMP ping on some systems)

## 🛠️ Installation

### 1. Clone or Download the Project

```bash
cd "d:\Projects\Ping Tools"
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

The following packages will be installed:
- Flask (Web framework)
- Flask-SocketIO (WebSocket support)
- python-socketio (Socket.IO client)
- ping3 (Python ping implementation)
- Flask-CORS (Cross-origin support)
- eventlet (Async networking)

### 3. Run the Application

```bash
python main.py
```

The server will start on `http://localhost:5000`

## 🚀 Quick Start

### Starting the Monitor

1. Open your web browser and navigate to `http://localhost:5000`
2. Click **"Add Servers"** to add servers to monitor
3. Enter servers in the format:
   ```
   Server Name,IP/Hostname
   ```
   Or just:
   ```
   IP/Hostname
   ```
4. Click **"Add Servers"** to save
5. Select your desired ping interval (1s, 5s, 10s, 30s, or 60s)
6. Click **"Start Monitoring"**

### Setting Up Email Reports

1. Click **"⚙️ Email Settings"** button
2. Configure your SMTP settings:
   - **SMTP Server**: smtp.gmail.com (for Gmail)
   - **SMTP Port**: 587
   - **Sender Email**: your-email@gmail.com
   - **Password**: Use [App Password](https://myaccount.google.com/apppasswords) for Gmail
   - **Recipients**: Enter one or more email addresses
3. Click **"Send Test Email"** to verify configuration
4. Click **"Save Configuration"**
5. Use **"📧 Send Email Report"** anytime to send current status

**Gmail Setup:**
- Enable 2-factor authentication
- Create App Password at https://myaccount.google.com/apppasswords
- Use App Password (not regular password) in the tool

### Example Server List

```
Google DNS,8.8.8.8
Cloudflare DNS,1.1.1.1
Local Router,192.168.1.1
www.google.com
Company Server,10.0.0.50
```

## 📁 File Import Format

### CSV Format
```csv
Name,Host
Google DNS,8.8.8.8
Cloudflare,1.1.1.1
Web Server,192.168.1.100
```

### TXT Format
```
Google DNS,8.8.8.8
Cloudflare,1.1.1.1
192.168.1.100
www.example.com
```

Lines starting with `#` are treated as comments and ignored.

## 🎯 Usage Guide

### Adding Servers

**Method 1: Manual Entry**
1. Click "Add Servers" button
2. Enter servers (one per line)
3. Click "Add Servers" to save

**Method 2: Import from File**
1. Click "Import File" button
2. Select a CSV or TXT file
3. Servers are automatically imported

**Method 3: Paste List**
1. Copy your server list from Excel, text file, etc.
2. Click "Add Servers"
3. Paste into the text area
4. Click "Add Servers" to save

### Monitoring Controls

- **Start Monitoring**: Begin pinging all servers at the selected interval
- **Stop Monitoring**: Pause all monitoring activities
- **Ping Interval**: Change how frequently servers are pinged (can be updated while running)

### Server Management

- **Delete**: Remove individual servers using the trash icon
- **Clear All**: Remove all servers from the list
- **Export**: Download current server list as CSV

### Status Indicators

- 🟢 **Green (UP)**: Server is responding
- 🔴 **Red (DOWN)**: Server is not responding
- 🟡 **Yellow (PENDING)**: Waiting for first ping result

### Response Time Colors

- **Green**: < 50ms (Excellent)
- **Yellow**: 50-150ms (Good)
- **Red**: > 150ms (Slow)

## 📊 Statistics Display

The top panel shows:
- **Total**: Total number of servers being monitored
- **Up**: Number of servers currently online
- **Down**: Number of servers currently offline
- **Current Time**: Real-time clock showing server time

## 🔧 Configuration

### Change Default Port

Edit `main.py`:
```python
socketio.run(app, host='0.0.0.0', port=5000, debug=False)
```

### Change Ping Timeout

Edit `ping_monitor.py`:
```python
def ping_host(self, host, timeout=2):  # Change timeout value
```

### Change Maximum Workers

Edit `ping_monitor.py`:
```python
def __init__(self, socketio, max_workers=100):  # Adjust worker count
```

## 🌐 Remote Access

To access the monitor from other devices on your network:

1. Find your computer's IP address:
   - Windows: `ipconfig`
   - Linux/Mac: `ifconfig` or `ip addr`

2. Access from another device: `http://YOUR_IP:5000`

3. For security, consider setting up authentication or using behind a reverse proxy

## 🐛 Troubleshooting

### Ping Not Working

**Windows**: Make sure you have firewall exceptions for ICMP
```bash
# Run as Administrator
netsh advfirewall firewall add rule name="ICMP Allow incoming V4 echo request" protocol=icmpv4:8,any dir=in action=allow
```

**Linux/Mac**: Run with sudo if needed
```bash
sudo python main.py
```

### Port Already in Use

Change the port in `main.py` or stop the conflicting service:
```bash
# Windows
netstat -ano | findstr :5000

# Linux/Mac
lsof -i :5000
```

### Database Issues

Delete the database file to reset:
```bash
rm ping_monitor.db
```

## 📦 Project Structure

```
Ping Tools/
│
├── main.py              # Flask application and API endpoints
├── database.py          # SQLite database management
├── ping_monitor.py      # Ping logic and concurrent operations
├── requirements.txt     # Python dependencies
│
├── templates/
│   └── index.html       # Web interface HTML
│
├── static/
│   ├── css/
│   │   └── styles.css   # Styling
│   └── js/
│       └── app.js       # Frontend JavaScript
│
└── ping_monitor.db      # SQLite database (created on first run)
```

## 🔐 Security Considerations

- **Local Network**: Best used within trusted networks
- **Authentication**: No built-in authentication - add if exposing to internet
- **HTTPS**: Consider using reverse proxy with SSL for production
- **Firewall**: Restrict access to port 5000 if needed

## 🚀 Advanced Features

### Customizing Ping Intervals

Add custom intervals by editing `templates/index.html`:
```html
<select id="pingInterval" class="control-select">
    <option value="1">1 second</option>
    <option value="5" selected>5 seconds</option>
    <option value="15">15 seconds</option>  <!-- Add custom -->
</select>
```

### Adding Email Alerts

Extend `ping_monitor.py` to send alerts when servers go down:
```python
# Add email notification logic in the ping_servers method
if current_status == 'down' and prev_status == 'up':
    send_alert_email(server)
```

## 📝 License

This project is open source and available for personal and commercial use.

## 🤝 Contributing

Feel free to submit issues, fork the repository, and create pull requests for any improvements.

## 📞 Support

For issues or questions:
1. Check the troubleshooting section
2. Review the configuration options
3. Check firewall and network settings

## 🎉 Acknowledgments

Built with:
- Flask - Web framework
- Socket.IO - Real-time communication
- SQLite - Database
- Python - Programming language

---

**Made with ❤️ for network administrators and IT professionals**

*Version 1.0 - January 2026*
