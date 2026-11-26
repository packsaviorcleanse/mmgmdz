# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
"""Thin wrapper — delegates to hephaestus.markdown.fixer."""

# Thin re-export wrapper — functionality moved to hephaestus.
# Remove in next release cycle after consumers are updated.
# See: HomericIntelligence/ProjectHephaestus#<PR>
from hephaestus.markdown.fixer import *  # noqa: F403

if __name__ == "__main__":
    from hephaestus.markdown.fixer import main

    main()
