"""
Unit tests for UserManager module.
Tests user registration, authentication, and profile management.
"""

import unittest
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from database import Database
from user_manager import UserManager


class TestUserManager(unittest.TestCase):
    """Test cases for UserManager class."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.db = Database()
        self.user_manager = UserManager(self.db)
        
        # Clean up test data
        self.db.execute("DELETE FROM users WHERE email LIKE 'test%@example.com'")
    
    def tearDown(self):
        """Clean up after tests."""
        self.db.execute("DELETE FROM users WHERE email LIKE 'test%@example.com'")
    
    def test_register_valid_user(self):
        """Test user registration with valid data."""
        result = self.user_manager.register(
            "Test User",
            "test1@example.com",
            "Password123"
        )
        self.assertTrue(result)
    
    def test_register_invalid_email(self):
        """Test registration fails with invalid email."""
        result = self.user_manager.register(
            "Test User",
            "invalid-email",
            "Password123"
        )
        self.assertFalse(result)
    
    def test_register_weak_password(self):
        """Test registration fails with weak password."""
        result = self.user_manager.register(
            "Test User",
            "test2@example.com",
            "weak"
        )
        self.assertFalse(result)
    
    def test_register_duplicate_email(self):
        """Test registration fails with duplicate email."""
        email = "test3@example.com"
        
        # First registration should succeed
        result1 = self.user_manager.register("User 1", email, "Password123")
        self.assertTrue(result1)
        
        # Second registration should fail
        result2 = self.user_manager.register("User 2", email, "Password456")
        self.assertFalse(result2)
    
    def test_authenticate_valid_credentials(self):
        """Test authentication with valid credentials."""
        email = "test4@example.com"
        password = "Password123"
        
        # Register user
        self.user_manager.register("Test User", email, password)
        
        # Authenticate
        user = self.user_manager.authenticate(email, password)
        self.assertIsNotNone(user)
        self.assertEqual(user['email'], email)
    
    def test_authenticate_invalid_password(self):
        """Test authentication fails with wrong password."""
        email = "test5@example.com"
        
        # Register user
        self.user_manager.register("Test User", email, "Password123")
        
        # Try to authenticate with wrong password
        user = self.user_manager.authenticate(email, "WrongPassword")
        self.assertIsNone(user)
    
    def test_authenticate_nonexistent_user(self):
        """Test authentication fails for non-existent user."""
        user = self.user_manager.authenticate("nonexistent@example.com", "Password123")
        self.assertIsNone(user)
    
    def test_get_user(self):
        """Test retrieving user by ID."""
        email = "test6@example.com"
        
        # Register and authenticate
        self.user_manager.register("Test User", email, "Password123")
        auth_user = self.user_manager.authenticate(email, "Password123")
        
        # Get user by ID
        user = self.user_manager.get_user(auth_user['id'])
        self.assertIsNotNone(user)
        self.assertEqual(user['email'], email)
    
    def test_update_profile(self):
        """Test updating user profile."""
        email = "test7@example.com"
        
        # Register user
        self.user_manager.register("Old Name", email, "Password123")
        user = self.user_manager.authenticate(email, "Password123")
        
        # Update profile
        result = self.user_manager.update_profile(user['id'], username="New Name")
        self.assertTrue(result)
        
        # Verify update
        updated_user = self.user_manager.get_user(user['id'])
        self.assertEqual(updated_user['username'], "New Name")
    
    def test_password_hashing(self):
        """Test that passwords are hashed."""
        password = "Password123"
        hash1 = UserManager._hash_password(password)
        hash2 = UserManager._hash_password(password)
        
        # Same password should produce same hash
        self.assertEqual(hash1, hash2)
        
        # Hash should not be the plain password
        self.assertNotEqual(hash1, password)
    
    def test_email_validation(self):
        """Test email validation."""
        valid_emails = [
            "user@example.com",
            "test.user@example.co.uk",
            "user+tag@example.com"
        ]
        
        invalid_emails = [
            "invalid",
            "@example.com",
            "user@",
            "user@.com"
        ]
        
        for email in valid_emails:
            self.assertTrue(UserManager._validate_email(email), f"{email} should be valid")
        
        for email in invalid_emails:
            self.assertFalse(UserManager._validate_email(email), f"{email} should be invalid")
    
    def test_password_validation(self):
        """Test password validation."""
        valid_passwords = [
            "Password123",
            "StrongP4ss",
            "MyP@ssw0rd"
        ]
        
        invalid_passwords = [
            "short",  # Too short
            "nouppercase1",  # No uppercase
            "NOLOWERCASE1",  # No lowercase (still fails our check)
            "NoNumbers",  # No numbers
        ]
        
        for password in valid_passwords:
            self.assertTrue(UserManager._validate_password(password), 
                          f"{password} should be valid")
        
        for password in invalid_passwords:
            self.assertFalse(UserManager._validate_password(password), 
                           f"{password} should be invalid")


if __name__ == '__main__':
    unittest.main()
