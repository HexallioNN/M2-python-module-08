import os
import sys

if __name__ == "__main__":
    is_venv = False
    try:
        if os.environ['VIRTUAL_ENV']:
            print("\nMATRIX STATUS: Welcome to the construct\n")
            print(f"Current Python: {sys.executable}")
            venv_path = sys.prefix
            print(f"Virtual Environment: {os.path.basename(venv_path)}")
            print(f"Environment Path: {venv_path}\n")
            print("SUCCESS: You're in an isolated environment!")
            print("Safe to install packages without affecting")
            print("the global system.\n")
            print("Package installation path:")
            print(os.path.join(sys.prefix, "lib", "python3.13",
                               "site-packages"))
    except KeyError:
        print("\nMATRIX STATUS: You're still plugged in\n")
        print(f"Current Python: {sys.executable}")
        print("Virtual Environment: None detected\n")
        print("WARNING: You're in the global environment!")
        print("The machines can see everything you install.\n")
        print("To enter the construct, run:")
        print("python -m venv matrix_env")
        print("source matrix_env/bin/activate  # On Unix")
        print(r"matrix_env\Scripts\activate     # On Windows")
        print("Then run this program again.")
