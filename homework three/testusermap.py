import unittest
from usermap import UserMap, PasswordError


class TestUserMap(unittest.TestCase):
    
    def test_add_user(self):
        """Test adding a user to the database"""
        um = UserMap()
        um.add_user("alice", "password123")
        self.assertEqual(len(um), 1)
        self.assertIn("alice", um)
    
    def test_duplicate_username(self):
        """Test that adding duplicate username raises RuntimeError"""
        um = UserMap()
        um.add_user("alice", "password123")
        with self.assertRaises(RuntimeError):
            um.add_user("alice", "different_password")
    
    def test_getitem(self):
        """Test retrieving a user record"""
        um = UserMap()
        um.add_user("bob", "mypassword")
        record = um["bob"]
        self.assertEqual(record.username, "bob")
    
    def test_getitem_not_found(self):
        """Test that accessing non-existent user raises KeyError"""
        um = UserMap()
        with self.assertRaises(KeyError):
            record = um["nobody"]
    
    def test_contains(self):
        """Test contains method"""
        um = UserMap()
        um.add_user("charlie", "pass")
        self.assertTrue("charlie" in um)
        self.assertFalse("nobody" in um)
    
    def test_update_password_success(self):
        """Test successful password update"""
        um = UserMap()
        um.add_user("dave", "oldpass")
        um.update_password("dave", "oldpass", "newpass")
        # Password was successfully updated (no exception raised)
    
    def test_update_password_wrong_current(self):
        """Test that wrong current password raises PasswordError"""
        um = UserMap()
        um.add_user("eve", "correct")
        with self.assertRaises(PasswordError):
            um.update_password("eve", "wrong", "newpass")
    
    def test_update_password_not_found(self):
        """Test that updating non-existent user raises KeyError"""
        um = UserMap()
        with self.assertRaises(KeyError):
            um.update_password("nobody", "pass", "newpass")
    
    def test_len(self):
        """Test length method"""
        um = UserMap()
        self.assertEqual(len(um), 0)
        um.add_user("user1", "pass1")
        self.assertEqual(len(um), 1)
        um.add_user("user2", "pass2")
        self.assertEqual(len(um), 2)
    
    def test_doubling(self):
        """Test that database handles many users"""
        um = UserMap()
        for i in range(20):
            um.add_user(f"user{i}", f"pass{i}")
        self.assertEqual(len(um), 20)
        for i in range(20):
            self.assertIn(f"user{i}", um)

if __name__ == '__main__':
    unittest.main()