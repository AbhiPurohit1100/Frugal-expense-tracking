"""
User management module for authentication and authorization.
"""

import hashlib
import re


class UserManager:
    """Manages user authentication and registration."""
    
    def __init__(self, database):
        """Initialize UserManager with database connection."""
        self.db = database
    
    def register(self, username, email, password):
        """
        Register a new user.
        
        Args:
            username: User's display name
            email: User's email address
            password: User's password
        
        Returns:
            bool: True if registration successful, False otherwise
        """
        # Validate inputs
        if not self._validate_email(email):
            print("Invalid email format.")
            return False
        
        if not self._validate_password(password):
            print("Password must be at least 8 characters with 1 uppercase and 1 number.")
            return False
        
        # Hash password
        password_hash = self._hash_password(password)
        
        try:
            self.db.execute(
                "INSERT INTO users (username, email, password_hash) VALUES (?, ?, ?)",
                (username, email, password_hash)
            )
            return True
        except Exception as e:
            print(f"Registration error: {e}")
            return False
    
    def authenticate(self, email, password):
        """
        Authenticate a user.
        
        Args:
            email: User's email
            password: User's password
        
        Returns:
            dict: User information if successful, None otherwise
        """
        password_hash = self._hash_password(password)
        
        user = self.db.fetchone(
            "SELECT id, username, email FROM users WHERE email = ? AND password_hash = ?",
            (email, password_hash)
        )
        
        if user:
            return {
                'id': user['id'],
                'username': user['username'],
                'email': user['email']
            }
        return None
    
    def get_user(self, user_id):
        """Get user by ID."""
        user = self.db.fetchone(
            "SELECT id, username, email FROM users WHERE id = ?",
            (user_id,)
        )
        
        if user:
            return dict(user)
        return None
    
    def update_profile(self, user_id, username=None, email=None):
        """Update user profile information."""
        if username:
            self.db.execute(
                "UPDATE users SET username = ? WHERE id = ?",
                (username, user_id)
            )
        
        if email and self._validate_email(email):
            self.db.execute(
                "UPDATE users SET email = ? WHERE id = ?",
                (email, user_id)
            )
        
        return True
    
    def change_password(self, user_id, old_password, new_password):
        """Change user password."""
        # Verify old password
        user = self.db.fetchone(
            "SELECT id FROM users WHERE id = ? AND password_hash = ?",
            (user_id, self._hash_password(old_password))
        )
        
        if not user:
            return False
        
        if not self._validate_password(new_password):
            return False
        
        new_hash = self._hash_password(new_password)
        self.db.execute(
            "UPDATE users SET password_hash = ? WHERE id = ?",
            (new_hash, user_id)
        )
        
        return True
    
    @staticmethod
    def _hash_password(password):
        """Hash password using SHA-256."""
        return hashlib.sha256(password.encode()).hexdigest()
    
    @staticmethod
    def _validate_email(email):
        """Validate email format."""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None
    
    @staticmethod
    def _validate_password(password):
        """Validate password strength."""
        if len(password) < 8:
            return False
        if not any(c.isupper() for c in password):
            return False
        if not any(c.isdigit() for c in password):
            return False
        return True
