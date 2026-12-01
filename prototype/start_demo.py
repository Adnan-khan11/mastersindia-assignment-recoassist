"""Start RecoAssist and optionally prompt for a Gemini API key without echoing it."""
import getpass
import os


def main():
    if not os.environ.get("GEMINI_API_KEY", "").strip():
        print("\nRecoAssist can run in sample mode or with live Gemini AI.")
        print("Create a key at https://aistudio.google.com/apikey")
        print("The key is entered hidden and is not saved to the project.\n")
        try:
            key = getpass.getpass("Paste Gemini API key (press Enter for sample-only mode): ").strip()
        except (EOFError, KeyboardInterrupt):
            key = ""
        if key:
            os.environ["GEMINI_API_KEY"] = key
    from server import main as run_server
    run_server()


if __name__ == "__main__":
    main()
