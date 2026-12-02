#!/usr/bin/env python3
"""Compatibility entry point for the Interest Mixer planner; use mixer.py for new commands."""
import sys
from mixer import *  # noqa: F401,F403 - retain the former script's import surface

if __name__ == "__main__":
    sys.exit(main())
