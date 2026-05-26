"""Async standup bot that collects team updates, detects blockers, and generates daily summaries for distributed teams"""

from .core import StandupBot

__all__ = ["StandupBot"]
__version__ = "1.0.0"
