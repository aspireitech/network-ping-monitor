import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from datetime import datetime
import json
import os


class EmailReporter:
    """Generate and send email reports"""
    
    def __init__(self, config_file='email_config.json'):
        self.config_file = config_file
        self.config = self.load_config()
    
    def load_config(self):
        """Load email configuration from file"""
        if os.path.exists(self.config_file):
            with open(self.config_file, 'r') as f:
                return json.load(f)
        return {
            'smtp_server': 'smtp.gmail.com',
            'smtp_port': 587,
            'sender_email': '',
            'sender_password': '',
            'recipient_emails': []
        }
    
    def save_config(self, config):
        """Save email configuration to file"""
        with open(self.config_file, 'w') as f:
            json.dump(config, f, indent=4)
        self.config = config
    
    def generate_html_report(self, servers, stats):
        """Generate beautiful HTML email report"""
        now = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        
        # Calculate percentages
        total = stats.get('total', 0)
        up_count = stats.get('up', 0)
        down_count = stats.get('down', 0)
        up_percent = (up_count / total * 100) if total > 0 else 0
        down_percent = (down_count / total * 100) if total > 0 else 0
        
        html = f"""
<!DOCTYPE html>
<html>
<head>
    <style>
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Arial, sans-serif;
            background-color: #f5f5f5;
            margin: 0;
            padding: 20px;
        }}
        .container {{
            max-width: 800px;
            margin: 0 auto;
            background: white;
            border-radius: 12px;
            overflow: hidden;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        }}
        .header {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 30px;
            text-align: center;
        }}
        .header h1 {{
            margin: 0;
            font-size: 28px;
        }}
        .header p {{
            margin: 10px 0 0 0;
            opacity: 0.9;
        }}
        .stats {{
            display: flex;
            justify-content: space-around;
            padding: 30px;
            background: #f8f9fa;
            border-bottom: 2px solid #e9ecef;
        }}
        .stat-box {{
            text-align: center;
            padding: 15px;
            background: white;
            border-radius: 8px;
            min-width: 120px;
            box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
        }}
        .stat-label {{
            font-size: 12px;
            color: #6c757d;
            text-transform: uppercase;
            font-weight: 600;
            letter-spacing: 0.5px;
        }}
        .stat-value {{
            font-size: 32px;
            font-weight: 700;
            margin-top: 8px;
        }}
        .stat-total .stat-value {{ color: #495057; }}
        .stat-up .stat-value {{ color: #28a745; }}
        .stat-down .stat-value {{ color: #dc3545; }}
        .stat-percent {{
            font-size: 14px;
            color: #6c757d;
            margin-top: 5px;
        }}
        .servers {{
            padding: 20px 30px;
        }}
        .section-title {{
            font-size: 18px;
            font-weight: 700;
            margin-bottom: 15px;
            color: #495057;
        }}
        .server-table {{
            width: 100%;
            border-collapse: collapse;
            margin-bottom: 20px;
        }}
        .server-table th {{
            background: #f8f9fa;
            padding: 12px;
            text-align: left;
            font-size: 12px;
            font-weight: 600;
            text-transform: uppercase;
            color: #6c757d;
            border-bottom: 2px solid #dee2e6;
        }}
        .server-table td {{
            padding: 12px;
            border-bottom: 1px solid #e9ecef;
            font-size: 14px;
        }}
        .server-table tr:hover {{
            background: #f8f9fa;
        }}
        .status-badge {{
            display: inline-block;
            padding: 4px 12px;
            border-radius: 20px;
            font-size: 11px;
            font-weight: 600;
            text-transform: uppercase;
        }}
        .status-up {{
            background: #d4edda;
            color: #155724;
        }}
        .status-down {{
            background: #f8d7da;
            color: #721c24;
        }}
        .response-time {{
            font-family: 'Courier New', monospace;
            font-weight: 600;
        }}
        .response-fast {{ color: #28a745; }}
        .response-medium {{ color: #ffc107; }}
        .response-slow {{ color: #dc3545; }}
        .downtime {{
            font-family: 'Courier New', monospace;
            color: #dc3545;
            font-weight: 600;
        }}
        .footer {{
            background: #f8f9fa;
            padding: 20px;
            text-align: center;
            color: #6c757d;
            font-size: 12px;
            border-top: 2px solid #e9ecef;
        }}
        .no-servers {{
            text-align: center;
            padding: 40px;
            color: #6c757d;
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🌐 Network Ping Monitor Report</h1>
            <p>Generated on {now}</p>
        </div>
        
        <div class="stats">
            <div class="stat-box stat-total">
                <div class="stat-label">Total Servers</div>
                <div class="stat-value">{total}</div>
            </div>
            <div class="stat-box stat-up">
                <div class="stat-label">Online</div>
                <div class="stat-value">{up_count}</div>
                <div class="stat-percent">{up_percent:.1f}%</div>
            </div>
            <div class="stat-box stat-down">
                <div class="stat-label">Offline</div>
                <div class="stat-value">{down_count}</div>
                <div class="stat-percent">{down_percent:.1f}%</div>
            </div>
        </div>
        
        <div class="servers">
"""
        
        # Separate servers by status
        down_servers = [s for s in servers if s.get('status') == 'down']
        up_servers = [s for s in servers if s.get('status') == 'up']
        
        if not servers:
            html += """
            <div class="no-servers">
                <p>No servers are being monitored.</p>
            </div>
"""
        else:
            # Down servers first (if any)
            if down_servers:
                html += """
            <div class="section-title" style="color: #dc3545;">⚠️ Offline Servers ({count})</div>
            <table class="server-table">
                <thead>
                    <tr>
                        <th>Status</th>
                        <th>Name</th>
                        <th>Host/IP</th>
                        <th>Downtime</th>
                    </tr>
                </thead>
                <tbody>
""".format(count=len(down_servers))
                
                for server in down_servers:
                    downtime = self.format_downtime(server.get('down_duration', 0))
                    html += f"""
                    <tr>
                        <td><span class="status-badge status-down">⚫ DOWN</span></td>
                        <td>{server.get('name', 'Unknown')}</td>
                        <td>{server.get('host', 'Unknown')}</td>
                        <td><span class="downtime">{downtime}</span></td>
                    </tr>
"""
                
                html += """
                </tbody>
            </table>
"""
            
            # Up servers
            if up_servers:
                html += """
            <div class="section-title" style="color: #28a745;">✅ Online Servers ({count})</div>
            <table class="server-table">
                <thead>
                    <tr>
                        <th>Status</th>
                        <th>Name</th>
                        <th>Host/IP</th>
                        <th>Response Time</th>
                    </tr>
                </thead>
                <tbody>
""".format(count=len(up_servers))
                
                for server in up_servers:
                    response_time = server.get('response_time')
                    if response_time is not None:
                        time_class = 'response-fast' if response_time < 50 else 'response-medium' if response_time < 150 else 'response-slow'
                        time_display = f'<span class="response-time {time_class}">{response_time} ms</span>'
                    else:
                        time_display = '--'
                    
                    html += f"""
                    <tr>
                        <td><span class="status-badge status-up">🟢 UP</span></td>
                        <td>{server.get('name', 'Unknown')}</td>
                        <td>{server.get('host', 'Unknown')}</td>
                        <td>{time_display}</td>
                    </tr>
"""
                
                html += """
                </tbody>
            </table>
"""
        
        html += """
        </div>
        
        <div class="footer">
            <p>Network Ping Monitor v1.0 | Cross-platform monitoring tool</p>
            <p>This is an automated report. Please do not reply to this email.</p>
        </div>
    </div>
</body>
</html>
"""
        
        return html
    
    def format_downtime(self, seconds):
        """Format downtime duration"""
        if seconds < 60:
            return f"{int(seconds)}s"
        elif seconds < 3600:
            minutes = int(seconds / 60)
            secs = int(seconds % 60)
            return f"{minutes}m {secs}s"
        else:
            hours = int(seconds / 3600)
            minutes = int((seconds % 3600) / 60)
            return f"{hours}h {minutes}m"
    
    def send_report(self, servers, stats, subject=None):
        """Send email report"""
        if not self.config.get('sender_email') or not self.config.get('recipient_emails'):
            return {
                'success': False,
                'error': 'Email configuration not set. Please configure email settings first.'
            }
        
        try:
            # Generate HTML report
            html_content = self.generate_html_report(servers, stats)
            
            # Create message
            msg = MIMEMultipart('alternative')
            msg['Subject'] = subject or f"Network Monitor Report - {datetime.now().strftime('%Y-%m-%d %H:%M')}"
            msg['From'] = self.config['sender_email']
            msg['To'] = ', '.join(self.config['recipient_emails'])
            
            # Attach HTML
            html_part = MIMEText(html_content, 'html')
            msg.attach(html_part)
            
            # Send email
            server = smtplib.SMTP(self.config['smtp_server'], self.config['smtp_port'])
            server.starttls()
            server.login(self.config['sender_email'], self.config['sender_password'])
            server.send_message(msg)
            server.quit()
            
            return {
                'success': True,
                'message': f"Report sent successfully to {len(self.config['recipient_emails'])} recipient(s)"
            }
        
        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }
