"""Start MediLens AI with the light theme, even if Windows or the browser is in dark mode.

Usage:  python run.py
"""
import os
import sys

THEME = {
    "STREAMLIT_THEME_BASE": "light",
    "STREAMLIT_THEME_PRIMARY_COLOR": "#0E5C63",
    "STREAMLIT_THEME_BACKGROUND_COLOR": "#F4F7F6",
    "STREAMLIT_THEME_SECONDARY_BACKGROUND_COLOR": "#EBF1F0",
    "STREAMLIT_THEME_TEXT_COLOR": "#14262B",
    "STREAMLIT_BROWSER_GATHER_USAGE_STATS": "false",
}
os.environ.update(THEME)

if __name__ == "__main__":
    from streamlit.web import cli

    here = os.path.dirname(os.path.abspath(__file__))
    sys.argv = ["streamlit", "run", os.path.join(here, "app.py")] + sys.argv[1:]
    sys.exit(cli.main())
