class DatabaseManager:
    def __init__(self):
        self.connected = False

    def connect(self):
        self.connected = True
        print("✅ Database Connected")

    def disconnect(self):
        self.connected = False
        print("❌ Database Disconnected")

    def status(self):
        if self.connected:
            return "Connected"
        return "Disconnected"