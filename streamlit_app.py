"""Streamlit Community Cloud entry point.

The application source is kept in the project subdirectory.
"""

from pathlib import Path
import runpy


if __name__ == "__main__":
    app = Path(__file__).resolve().parent / "Multimodel-Engagement-Agent-main" / "streamlit_app.py"
    runpy.run_path(str(app), run_name="__main__")
