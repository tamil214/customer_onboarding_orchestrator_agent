"""Command-line interface for Customer Onboarding."""

import argparse

from onboarding import __version__


def main() -> None:
    """Entry point for the ``onboarding`` command."""
    parser = argparse.ArgumentParser(
        prog="onboarding",
        description="Customer Onboarding - Customer onboarding checklist and handoff copilot.",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"customer-onboarding {__version__}",
    )
    parser.parse_args()
