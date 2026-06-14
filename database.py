"""
Database module for storing analysis history using SQLite.
"""
import sqlite3
import json
from datetime import datetime
import os


class AnalysisDatabase:
    """Handles all database operations for storing and retrieving analyses."""
    
    def __init__(self, db_path: str = "career_mentor.db"):
        """Initialize database connection."""
        self.db_path = db_path
        self.init_database()
    
    def init_database(self):
        """Create database tables if they don't exist."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                user_id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS analyses (
                analysis_id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                resume_name TEXT NOT NULL,
                job_title TEXT NOT NULL,
                match_score REAL NOT NULL,
                skills_found TEXT NOT NULL,
                missing_skills TEXT NOT NULL,
                strengths TEXT NOT NULL,
                improvements TEXT NOT NULL,
                ats_tips TEXT NOT NULL,
                learning_roadmap TEXT NOT NULL,
                full_analysis TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(user_id)
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def get_or_create_user(self, username: str) -> int:
        """Get user ID or create new user if doesn't exist."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('SELECT user_id FROM users WHERE username = ?', (username,))
        result = cursor.fetchone()
        
        if result:
            user_id = result[0]
        else:
            cursor.execute('INSERT INTO users (username) VALUES (?)', (username,))
            user_id = cursor.lastrowid
        
        conn.commit()
        conn.close()
        return user_id
    
    def save_analysis(self, user_id: int, resume_name: str, job_title: str, 
                     analysis_data: dict) -> int:
        """Save analysis results to database."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO analyses 
            (user_id, resume_name, job_title, match_score, skills_found, 
             missing_skills, strengths, improvements, ats_tips, learning_roadmap, full_analysis)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            user_id,
            resume_name,
            job_title,
            analysis_data.get('match_score', 0),
            json.dumps(analysis_data.get('skills_found', [])),
            json.dumps(analysis_data.get('missing_skills', [])),
            json.dumps(analysis_data.get('strengths', [])),
            json.dumps(analysis_data.get('improvements', [])),
            json.dumps(analysis_data.get('ats_tips', [])),
            json.dumps(analysis_data.get('learning_roadmap', {})),
            json.dumps(analysis_data)
        ))
        
        analysis_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return analysis_id
    
    def get_user_analyses(self, user_id: int) -> list:
        """Retrieve all analyses for a user."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT analysis_id, resume_name, job_title, match_score, created_at
            FROM analyses
            WHERE user_id = ?
            ORDER BY created_at DESC
        ''', (user_id,))
        
        results = cursor.fetchall()
        conn.close()
        
        analyses = []
        for row in results:
            analyses.append({
                'analysis_id': row[0],
                'resume_name': row[1],
                'job_title': row[2],
                'match_score': row[3],
                'created_at': row[4]
            })
        
        return analyses
    
    def get_analysis_by_id(self, analysis_id: int) -> dict:
        """Retrieve a specific analysis by ID."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('SELECT full_analysis FROM analyses WHERE analysis_id = ?', 
                      (analysis_id,))
        result = cursor.fetchone()
        conn.close()
        
        if result:
            return json.loads(result[0])
        return None
