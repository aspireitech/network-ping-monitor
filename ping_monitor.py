import platform
import subprocess
import threading
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime
import time


class PingMonitor:
    """Monitor multiple servers with concurrent ping operations"""
    
    def __init__(self, socketio, max_workers=100):
        self.socketio = socketio
        self.max_workers = max_workers
        self.server_status = {}  # Track status and downtime for each server
        self.lock = threading.Lock()
    
    def ping_host(self, host, timeout=2):
        """
        Ping a single host and return the result
        
        Args:
            host: hostname or IP address
            timeout: timeout in seconds
            
        Returns:
            dict with status, response_time, and error
        """
        # Determine ping parameters based on OS
        param = '-n' if platform.system().lower() == 'windows' else '-c'
        timeout_param = '-w' if platform.system().lower() == 'windows' else '-W'
        
        # Build ping command
        command = ['ping', param, '1', timeout_param, str(timeout * 1000 if platform.system().lower() == 'windows' else timeout), host]
        
        try:
            start_time = time.time()
            
            # Execute ping
            result = subprocess.run(
                command,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                timeout=timeout + 1,
                text=True
            )
            
            response_time = (time.time() - start_time) * 1000  # Convert to milliseconds
            
            # Check if ping was successful
            if result.returncode == 0:
                # Try to extract actual ping time from output
                output = result.stdout.lower()
                
                # Parse response time from ping output
                if 'time=' in output or 'time<' in output:
                    try:
                        # Windows: "time=XXms" or "time<1ms"
                        # Linux: "time=XX.X ms"
                        if 'time<' in output:
                            response_time = 0.5
                        else:
                            time_str = output.split('time=')[1].split('ms')[0].strip()
                            response_time = float(time_str)
                    except:
                        pass  # Use calculated time if parsing fails
                
                return {
                    'status': 'up',
                    'response_time': round(response_time, 2),
                    'error': None
                }
            else:
                return {
                    'status': 'down',
                    'response_time': None,
                    'error': 'Host unreachable'
                }
        
        except subprocess.TimeoutExpired:
            return {
                'status': 'down',
                'response_time': None,
                'error': 'Timeout'
            }
        except Exception as e:
            return {
                'status': 'down',
                'response_time': None,
                'error': str(e)
            }
    
    def ping_servers(self, servers):
        """
        Ping multiple servers concurrently
        
        Args:
            servers: list of server dictionaries with 'id', 'host', and 'name'
        """
        results = []
        
        # Use ThreadPoolExecutor for concurrent pings
        with ThreadPoolExecutor(max_workers=min(self.max_workers, len(servers))) as executor:
            # Submit all ping tasks
            future_to_server = {
                executor.submit(self.ping_host, server['host']): server 
                for server in servers
            }
            
            # Collect results as they complete
            for future in as_completed(future_to_server):
                server = future_to_server[future]
                try:
                    ping_result = future.result()
                    
                    # Update server status tracking
                    with self.lock:
                        server_id = server['id']
                        current_status = ping_result['status']
                        
                        if server_id not in self.server_status:
                            self.server_status[server_id] = {
                                'status': current_status,
                                'down_since': None,
                                'down_duration': 0,
                                'last_check': datetime.now()
                            }
                        
                        prev_status = self.server_status[server_id]['status']
                        
                        # Track downtime
                        if current_status == 'down':
                            if prev_status == 'up':
                                # Just went down
                                self.server_status[server_id]['down_since'] = datetime.now()
                                self.server_status[server_id]['down_duration'] = 0
                            else:
                                # Still down, calculate duration
                                if self.server_status[server_id]['down_since']:
                                    down_since = self.server_status[server_id]['down_since']
                                    duration = (datetime.now() - down_since).total_seconds()
                                    self.server_status[server_id]['down_duration'] = duration
                        else:
                            # Server is up
                            if prev_status == 'down':
                                # Just came back up
                                self.server_status[server_id]['down_since'] = None
                                self.server_status[server_id]['down_duration'] = 0
                        
                        self.server_status[server_id]['status'] = current_status
                        self.server_status[server_id]['last_check'] = datetime.now()
                    
                    # Prepare result for client
                    result = {
                        'id': server['id'],
                        'host': server['host'],
                        'name': server['name'],
                        'status': ping_result['status'],
                        'response_time': ping_result['response_time'],
                        'error': ping_result['error'],
                        'down_since': self.server_status[server_id]['down_since'].strftime('%Y-%m-%d %H:%M:%S') if self.server_status[server_id]['down_since'] else None,
                        'down_duration': int(self.server_status[server_id]['down_duration']),
                        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                    }
                    
                    results.append(result)
                    
                except Exception as e:
                    # Handle any errors during ping
                    results.append({
                        'id': server['id'],
                        'host': server['host'],
                        'name': server['name'],
                        'status': 'error',
                        'response_time': None,
                        'error': str(e),
                        'down_since': None,
                        'down_duration': 0,
                        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                    })
        
        # Emit results to all connected clients
        if results:
            self.socketio.emit('ping_results', {'results': results})
        
        return results
    
    def get_statistics(self):
        """Get overall monitoring statistics"""
        with self.lock:
            total = len(self.server_status)
            up = sum(1 for s in self.server_status.values() if s['status'] == 'up')
            down = total - up
            
            return {
                'total': total,
                'up': up,
                'down': down
            }
