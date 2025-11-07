import sqlite3
import hashlib
import re
from typing import Optional, Dict

class AuthManager:
    def __init__(self, db_path="wellness_data.db"):
        self.db_path = db_path
        self.init_auth_db()
    
    def init_auth_db(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                email TEXT UNIQUE,
                phone TEXT UNIQUE,
                password_hash TEXT NOT NULL,
                name TEXT,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def hash_password(self, password: str) -> str:
        return hashlib.sha256(password.encode()).hexdigest()
    
    def validate_email(self, email: str) -> bool:
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None
    
    def validate_phone(self, phone: str) -> bool:
        pattern = r'^\+?[\d\s\-\(\)]{10,15}$'
        return re.match(pattern, phone.replace(' ', '').replace('-', '')) is not None
    
    def register_user(self, email: str = None, phone: str = None, password: str = None, name: str = None) -> Dict:
        # Convert empty strings to None
        email = email if email and email.strip() else None
        phone = phone if phone and phone.strip() else None
        name = name if name and name.strip() else None
        
        if not password or len(password) < 6:
            return {"success": False, "message": "Password must be at least 6 characters"}
        
        if not email and not phone:
            return {"success": False, "message": "Email or phone number required"}
        
        if email and not self.validate_email(email):
            return {"success": False, "message": "Invalid email format"}
        
        if phone and not self.validate_phone(phone):
            return {"success": False, "message": "Invalid phone number format"}
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                INSERT INTO users (email, phone, password_hash, name)
                VALUES (?, ?, ?, ?)
            ''', (email, phone, self.hash_password(password), name))
            
            user_id = cursor.lastrowid
            conn.commit()
            conn.close()
            
            return {
                "success": True, 
                "message": "Account created successfully",
                "user_id": str(user_id),
                "email": email,
                "phone": phone,
                "name": name
            }
            
        except sqlite3.IntegrityError:
            conn.close()
            return {"success": False, "message": "Email or phone already exists"}
    
    def login_user(self, login: str, password: str) -> Dict:
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Check if login is email or phone
        if self.validate_email(login):
            cursor.execute('SELECT id, email, phone, name FROM users WHERE email = ? AND password_hash = ?', 
                         (login, self.hash_password(password)))
        else:
            cursor.execute('SELECT id, email, phone, name FROM users WHERE phone = ? AND password_hash = ?', 
                         (login, self.hash_password(password)))
        
        user = cursor.fetchone()
        conn.close()
        
        if user:
            return {
                "success": True,
                "message": "Login successful",
                "user_id": str(user[0]),
                "email": user[1],
                "phone": user[2],
                "name": user[3]
            }
        else:
            return {"success": False, "message": "Invalid credentials"}