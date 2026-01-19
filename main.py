from flask import Flask, render_template, request, jsonify
from flask_socketio import SocketIO, emit
from flask_cors import CORS
import threading
import time
from datetime import datetime
from database import Database
from ping_monitor import PingMonitor
from email_reporter import EmailReporter

app = Flask(__name__)
app.config['SECRET_KEY'] = 'ping-tools-secret-key-2026'
CORS(app)
socketio = SocketIO(app, cors_allowed_origins="*", async_mode='threading')

# Initialize database and ping monitor
db = Database()
ping_monitor = PingMonitor(socketio)
email_reporter = EmailReporter()

# Global variables
monitoring_active = False
monitoring_thread = None
current_interval = 5  # Default ping interval in seconds


@app.route('/')
def index():
    """Serve the main web interface"""
    return render_template('index.html')


@app.route('/api/servers', methods=['GET'])
def get_servers():
    """Get all saved servers"""
    servers = db.get_all_servers()
    return jsonify({'servers': servers})


@app.route('/api/servers', methods=['POST'])
def add_servers():
    """Add new servers to the list"""
    data = request.json
    servers = data.get('servers', [])
    
    if not servers:
        return jsonify({'error': 'No servers provided'}), 400
    
    added_count = 0
    for server in servers:
        host = server.get('host', '').strip()
        name = server.get('name', host).strip()
        
        if host:
            db.add_server(host, name)
            added_count += 1
    
    return jsonify({'message': f'{added_count} servers added successfully'})


@app.route('/api/servers/<int:server_id>', methods=['DELETE'])
def delete_server(server_id):
    """Delete a server from the list"""
    db.delete_server(server_id)
    return jsonify({'message': 'Server deleted successfully'})


@app.route('/api/servers/clear', methods=['DELETE'])
def clear_servers():
    """Clear all servers"""
    db.clear_all_servers()
    return jsonify({'message': 'All servers cleared'})


@app.route('/api/servers/import', methods=['POST'])
def import_servers():
    """Import servers from CSV/TXT file"""
    if 'file' not in request.files:
        return jsonify({'error': 'No file provided'}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    try:
        content = file.read().decode('utf-8')
        lines = content.strip().split('\n')
        
        added_count = 0
        for line in lines:
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            
            # Support CSV format: name,host or just host
            parts = [p.strip() for p in line.split(',')]
            if len(parts) >= 2:
                name, host = parts[0], parts[1]
            else:
                host = parts[0]
                name = host
            
            if host:
                db.add_server(host, name)
                added_count += 1
        
        return jsonify({'message': f'{added_count} servers imported successfully'})
    except Exception as e:
        return jsonify({'error': f'Import failed: {str(e)}'}), 500


@app.route('/api/monitoring/start', methods=['POST'])
def start_monitoring():
    """Start the ping monitoring"""
    global monitoring_active, monitoring_thread, current_interval
    
    data = request.json
    interval = data.get('interval', 5)
    current_interval = interval
    
    if not monitoring_active:
        monitoring_active = True
        monitoring_thread = threading.Thread(target=monitoring_loop, daemon=True)
        monitoring_thread.start()
        return jsonify({'message': 'Monitoring started', 'interval': interval})
    
    # Update interval if already running
    current_interval = interval
    return jsonify({'message': 'Monitoring interval updated', 'interval': interval})


@app.route('/api/monitoring/stop', methods=['POST'])
def stop_monitoring():
    """Stop the ping monitoring"""
    global monitoring_active
    monitoring_active = False
    return jsonify({'message': 'Monitoring stopped'})


@app.route('/api/monitoring/status', methods=['GET'])
def get_monitoring_status():
    """Get current monitoring status"""
    return jsonify({
        'active': monitoring_active,
        'interval': current_interval,
      


@app.route('/api/email/config', methods=['GET'])
def get_email_config():
    """Get email configuration (without password)"""
    config = email_reporter.load_config()
    # Don't send password to client
    safe_config = {
        'smtp_server': config.get('smtp_server', ''),
        'smtp_port': config.get('smtp_port', 587),
        'sender_email': config.get('sender_email', ''),
        'recipient_emails': config.get('recipient_emails', [])
    }
    return jsonify(safe_config)


@app.route('/api/email/config', methods=['POST'])
def save_email_config():
    """Save email configuration"""
    data = request.json
    
    config = {
        'smtp_server': data.get('smtp_server', 'smtp.gmail.com'),
        'smtp_port': int(data.get('smtp_port', 587)),
        'sender_email': data.get('sender_email', ''),
        'sender_password': data.get('sender_password', ''),
        'recipient_emails': data.get('recipient_emails', [])
    }
    
    # If password is empty string and config exists, keep old password
    if not config['sender_password']:
        old_config = email_reporter.load_config()
        config['sender_password'] = old_config.get('sender_password', '')
    
    email_reporter.save_config(config)
    return jsonify({'message': 'Email configuration saved successfully'})


@app.route('/api/email/send-report', methods=['POST'])
def send_email_report():
    """Send email report with current server status"""
    try:
        # Get current server data
        servers = db.get_all_servers()
        
        # Get current status from ping monitor
        server_results = []
        for server in servers:
            server_status = ping_monitor.server_status.get(server['id'], {})
            server_results.append({
                'id': server['id'],
                'name': server['name'],
                'host': server['host'],
                'status': server_status.get('status', 'pending'),
                'response_time': None,  # Will be filled from latest ping
                'down_duration': server_status.get('down_duration', 0)
            })
        
        # Get statistics
        stats = ping_monitor.get_statistics()
        
        # Send report
        result = email_reporter.send_report(server_results, stats)
        
        if result['success']:
            return jsonify({'message': result['message']})
        else:
            return jsonify({'error': result['error']}), 500
    
    except Exception as e:
        return jsonify({'error': f'Failed to send report: {str(e)}'}), 500


@app.route('/api/email/test', methods=['POST'])
def test_email():
    """Send a test email"""
    try:
        result = email_reporter.send_report(
            [],
            {'total': 0, 'up': 0, 'down': 0},
            subject='Network Monitor - Test Email'
        )
        
        if result['success']:
            return jsonify({'message': 'Test email sent successfully!'})
        else:
            return jsonify({'error': result['error']}), 500
    
    except Exception as e:
        return jsonify({'error': f'Failed to send test email: {str(e)}'}), 500  'server_count': len(db.get_all_servers())
    })


def monitoring_loop():
    """Main monitoring loop that runs in a separate thread"""
    global monitoring_active, current_interval
    
    while monitoring_active:
        servers = db.get_all_servers()
        
        if servers:
            # Emit current time
            socketio.emit('time_update', {
                'time': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            })
            
            # Ping all servers concurrently
            ping_monitor.ping_servers(servers)
        
        # Wait for the configured interval
        time.sleep(current_interval)


@socketio.on('connect')
def handle_connect():
    """Handle client connection"""
    print('Client connected')
    emit('connected', {'data': 'Connected to ping monitor'})


@socketio.on('disconnect')
def handle_disconnect():
    """Handle client disconnection"""
    print('Client disconnected')


if __name__ == '__main__':
    print("=" * 60)
    print("Network Ping Monitoring Tool")
    print("=" * 60)
    print(f"Starting server at http://localhost:5000")
    print("Press Ctrl+C to stop")
    print("=" * 60)
    socketio.run(app, host='0.0.0.0', port=5000, debug=False)
