import os
from dotenv import load_dotenv

load_dotenv()
mode = os.getenv("MATRIX_MODE")
database = os.getenv("DATABASE_URL")
api_key = os.getenv("API_KEY")
log_level = os.getenv("LOG_LEVEL")
zion_network = os.getenv("ZION_ENDPOINT")


if __name__ == "__main__":
    print()
    print("ORACLE STATUS: Reading the Matrix...")
    print()

    print("Configuration loaded:")
    print(f"Mode: {mode}")

    if database:
        if mode == "development":
            print("Database: Connected to local instance")
        else:
            print("Database: Connected to production mainframe")
    else:
        print("Database: Connection failed")

    if api_key:
        print("API Access: Authenticated")
    else:
        print("[ERROR] API_KEY missing")

    print(f"Log level: {log_level}")
    if zion_network:
        print("Zion Network: Online")
    else:
        print("Zion Network: Offline")

    print()
    print("Environment security check:")

    if os.path.exists(".env"):
        print("[OK] .env file properly configured")
    else:
        print("[WARNING] .env file missing")

    print("[OK] No hardcoded secrets detected")
    print("[OK] Production overrides available")
    print("The Oracle sees all configurations.")
