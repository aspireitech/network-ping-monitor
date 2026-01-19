import sqlite3
import threading
from datetime import datetime


class Database:
    """Database handler for server list persistence"""
    
    def __init__(self, db_file='ping_monitor.db'):
        self.db_file = db_file
        self.lock = threading.Lock()
        self._initialize_db()
    
    def _initialize_db(self):
        """Create the database tables if they don't exist"""
        with self.lock:
            conn = sqlite3.connect(self.db_file)
            cursor = conn.cursor()
            
            # Create servers table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS servers (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    host TEXT NOT NULL UNIQUE,
                    name TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            # Create ping history table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS ping_history (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    server_id INTEGER,
                    status TEXT,
                    response_time REAL,
                    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (server_id) REFERENCES servers (id)
                )
            ''')
            
            conn.commit()
            conn.close()
    
    def add_server(self, host, name=None):
        """Add a new server to the database"""
        if name is None:
            name = host
        
        with self.lock:
            conn = sqlite3.connect(self.db_file)
            cursor = conn.cursor()
            
            try:
                cursor.execute(
                    'INSERT INTO servers (host, name) VALUES (?, ?)',
                    (host, name)
                )
                conn.commit()
                server_id = cursor.lastrowid
                conn.close()
                return server_id
            except sqlite3.IntegrityError:
                # Server already exists, update it
                cursor.execute(
                    'UPDATE servers SET name = ?, updated_at = CURRENT_TIMESTAMP WHERE host = ?',
                    (name, host)
                )
                conn.commit()
                cursor.execute('SELECT id FROM servers WHERE host = ?', (host,))
                server_id = cursor.fetchone()[0]
                conn.close()
                return server_id
    
    def get_all_servers(self):
        """Get all servers from the database"""
        with self.lock:
            conn = sqlite3.connect(self.db_file)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            
            cursor.execute('SELECT * FROM servers ORDER BY name ASC')
            rows = cursor.fetchall()
            
            servers = []
            for row in rows:
                servers.append({
                    'id': row['id'],
                    'host': row['host'],
                    'name': row['name'],
                    'created_at': row['created_at']
                })
            
            conn.close()
            return servers
    
    def delete_server(self, server_id):
        """Delete a server from the database"""
        with self.lock:
            conn = sqlite3.connect(self.db_file)
            cursor = conn.cursor()
            
            cursor.execute('DELETE FROM servers WHERE id = ?', (server_id,))
            cursor.execute('DELETE FROM ping_history WHERE server_id = ?', (server_id,))
            
            conn.commit()
            conn.close()
    
    def clear_all_servers(self):
        """Clear all servers from the database"""
        with self.lock:
            conn = sqlite3.connect(self.db_file)
            cursor = conn.cursor()
            
            cursor.execute('DELETE FROM servers')
            cursor.execute('DELETE FROM ping_history')
            
            conn.commit()
            conn.close()
    
    def add_ping_record(self, server_id, status, response_time):
        """Add a ping record to the history"""
        with self.lock:
            conn = sqlite3.connect(self.db_file)
            cursor = conn.cursor()
            
            cursor.execute(
                'INSERT INTO ping_history (server_id, status, response_time) VALUES (?, ?, ?)',
                (server_id, status, response_time)
            )
            
            conn.commit()
            conn.close()
    
    def get_ping_history(self, server_id, limit=100):
        """Get ping history for a specific server"""
        with self.lock:
            conn = sqlite3.connect(self.db_file)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            
            cursor.execute(
                'SELECT * FROM ping_history WHERE server_id = ? ORDER BY timestamp DESC LIMIT ?',
                (server_id, limit)
            )
            rows = cursor.fetchall()
            
            history = []
            for row in rows:
                history.append({
                    'status': row['status'],
                    'response_time': row['response_time'],
                    'timestamp': row['timestamp']
                })
            
            conn.close()
            return history
