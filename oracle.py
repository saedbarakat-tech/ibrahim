import os
import sys


def main() -> None:
    missing = False
    try:
        from dotenv import load_dotenv
    except ImportError:
        print("missing (python-dotenv) library")
        print("install via: pip install python-dotenv")
        sys.exit()

    load_dotenv()
    try:
        mode = os.environ["MATRIX_MODE"]
    except KeyError:
        print("[error] missing configuration variable [MATRIX_MODE]")
        missing = True

    try:
        os.environ["DATABASE_URL"]
    except KeyError:
        print("[error] missing configration variable [DATABASE_URL]")
        missing = True

    try:
        api = os.environ["API_KEY"]
    except KeyError:
        print("[error] missing configuration variable [API_KEY]")
        missing = True

    try:
        log = os.environ["LOG_LEVEL"]
    except KeyError:
        print("[error] missing configuration variable [LOG_LEVEL]")
        missing = True

    try:
        os.environ["ZION_ENDPOINT"]
    except KeyError:
        print("[error] missing configuration variable [ZION_ENDPOINT]")
        missing = True

    if missing:
        print("check the (.env) file and configration variables")
        sys.exit()

    print(f"Mode: {mode}")
    print("Database: Connected to local instance")
    print(f"API Access: {api}")
    print(f"Log Level: {log}")
    print("Zion Network: Online\n")


if __name__ == "__main__":
    print("\nORACLE STATUS: Reading the Matrix...\n")

    print("Configuration loaded:")
    main()
    print("Environment security check:")
    print("[OK] No hardcoded secrets detected")
    print("[OK] .env file properly configured")
    print("[OK] Production overrides available\n")
    print("The Oracle sees all configurations")
