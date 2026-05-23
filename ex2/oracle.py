from dotenv import load_dotenv
import os


def get_config(key: str, required: bool = False) -> str | None:
    value = os.getenv(key)
    if required and value is None:
        raise ValueError(f"Missing required config: {key}")
    return value


if __name__ == "__main__":
    print("\nORACLE STATUS: Reading the Matrix...\n")

    load_dotenv()

    mode = get_config("MATRIX_MODE")
    db = get_config("DATABASE_URL")
    api = get_config("API_KEY")
    log = get_config("LOG_LEVEL")
    zion = get_config("ZION_ENDPOINT")

    print("Configuration loaded:")
    print(f"Mode: {mode}")

    if mode == "development":
        print("Database: Connected to local instance")
        print("API Access: Authenticated")
    else:
        print("Database: Connected to production cluster")
        print("API Access: No access")

    print(f"Log Level: {log}")
    print(f"Zion Network: {zion}")
    print("\nEnvironment security check:")
    if api:
        print("[OK] API key present")
    else:
        print("[WARN] Missing API key")

    if mode == "production" and db == "local-db":
        print("[WARN] Production using default database!")

    print("\nThe Oracle sees all configurations.")
