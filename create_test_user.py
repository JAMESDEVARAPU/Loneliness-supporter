import sys
sys.path.append('src')
from auth import AuthManager

# Create auth manager and test user
auth = AuthManager()

# Create a test user
result = auth.register_user(
    email="test@test.com",
    password="123456",
    name="Test User"
)

print("Test user creation result:", result)

# Test login
login_result = auth.login_user("test@test.com", "123456")
print("Test login result:", login_result)