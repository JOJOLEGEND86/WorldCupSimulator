import subprocess
import sys



def main():
    """
    Launch the Streamlit application from the command line.
    """

    # Start the Streamlit UI using the current Python interpreter.
    subprocess.run([
        sys.executable,
        "-m",
        "streamlit",
        "run",
        "app.py"
    ])


if __name__ == "__main__":
    # Run the application only when this file is executed directly.
    main()