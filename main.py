from backend.config import APP_NAME, VERSION
from backend.database.database_manager import DatabaseManager

print("=" * 40)
print(APP_NAME)
print(f"Version: {VERSION}")
print("=" * 40)
print("Hello")
print("bye")
db = DatabaseManager()

db.connect()

print("Database Status:", db.status())

db.disconnect()