#!/usr/bin/env python3
"""Main entry point for Todo application."""

import sys
import os

# Add the src directory to the path so imports work correctly
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from cli.app import TodoCLI


def main() -> None:
    """Run the Todo application."""
    app = TodoCLI()
    app.run()


if __name__ == "__main__":
    main()
