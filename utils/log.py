"""Minimal logging configuration."""

from __future__ import annotations

import logging

_CONFIGURED = False


def get_logger(name: str, verbose: bool = False) -> logging.Logger:
    """Return a logger, configuring the root handler once."""
    global _CONFIGURED
    if not _CONFIGURED:
        logging.basicConfig(format="%(levelname)s: %(message)s")
        _CONFIGURED = True
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG if verbose else logging.INFO)
    return logger
