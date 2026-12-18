"""Tests for the shared Flask application in src/bug_tracker/main.py.

The test modules import the application as ``main``, so the application
folder is added to the import path here. Run from the repository root:

    python -m unittest discover -s tests -t .
"""
import sys
from pathlib import Path

APP_DIR = str(Path(__file__).resolve().parent.parent / "src" / "bug_tracker")
if APP_DIR not in sys.path:
    sys.path.insert(0, APP_DIR)
