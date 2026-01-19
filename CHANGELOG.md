# Changelog

All notable changes to the Network Ping Monitor project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-01-18

### Added
- Initial release of Network Ping Monitor
- Real-time ping monitoring with WebSocket updates
- Support for 1000+ concurrent server monitoring
- Configurable ping intervals (1s, 5s, 10s, 30s, 60s)
- SQLite database for persistent server list storage
- Import servers from CSV/TXT files
- Export server list to CSV
- Paste multiple servers at once
- Color-coded status indicators (Green=Up, Red=Down)
- Response time display in milliseconds
- Downtime tracking with duration display
- Real-time statistics (Total, Up, Down)
- Cross-platform support (Windows, Linux, macOS)
- Modern responsive web interface
- Manual server add/delete functionality
- Current time display
- Multi-threaded concurrent pinging
- Automatic server list persistence

### Features
- Web-based dashboard accessible from any browser
- No admin privileges required
- Virtual environment support
- Clean and intuitive UI
- Mobile-responsive design

### Technical
- Flask backend with Flask-SocketIO
- SQLite database
- Concurrent ping operations using ThreadPoolExecutor
- WebSocket real-time communication
- RESTful API endpoints

## [Unreleased]

### Planned Features
- Email report generation
- Historical data tracking
- Performance graphs and charts
- Alert notifications (Email, SMS, Slack)
- Server groups and tags
- HTTP/HTTPS endpoint monitoring
- SSL certificate expiration monitoring
- Custom notification rules
- User authentication
- Multi-user support
- API for external integrations
- Mobile app
