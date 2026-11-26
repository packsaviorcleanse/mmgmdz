#!/usr/bin/env python3
# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
"""Thin wrapper — delegates to hephaestus.automation.planner.main().

This script is kept for backwards compatibility. Use `hephaestus-plan-issues` instead.
"""

import sys

from hephaestus.automation.planner import main

if __name__ == "__main__":
    sys.exit(main())
