import sqlite3
import json
from datetime import datetime

class DatabaseManager:
    def __init__(self, db_path="neuralink_data/neuralink.db"):
        self.db_path = db_path
        self.init_database()
    
    def init_database(self):
        """Initialize database tables"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # User actions table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS user_actions (
                id INTEGER PRIMARY KEY,
                timestamp TEXT,
                action_type TEXT,
                action_data TEXT,
                screen_data TEXT,
                audio_data TEXT,
                biometric_data TEXT
            )
        """)
        
        # Workflows table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS learned_workflows (
                id INTEGER PRIMARY KEY,
                name TEXT,
                actions TEXT,
                success_rate REAL,
                created_at TEXT
            )
        """)
        
        conn.commit()
        conn.close()
    
    def save_action(self, action_data):
        """Save user action to database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("""
            INSERT INTO user_actions (timestamp, action_type, action_data, screen_data, audio_data, biometric_data)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            action_data['timestamp'].isoformat(),
            action_data['type'],
            json.dumps(action_data['data']),
            json.dumps({}),
            json.dumps({}),
            json.dumps({})
        ))
        
        conn.commit()
        conn.close()
    
    def get_recent_actions(self, limit=100):
        """Get recent user actions"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT * FROM user_actions 
            ORDER BY timestamp DESC 
            LIMIT ?
        """, (limit,))
        
        results = cursor.fetchall()
        conn.close()
        
        return results