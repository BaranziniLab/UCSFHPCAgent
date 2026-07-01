"""Command-line entry point for UCSFHPCAgent."""

import logging
import os

from ucsfhpcagent.server import main as server_main

logger = logging.getLogger("UCSFHPCAgent")


def main() -> None:
    log_level = os.getenv("UCSF_HPC_LOG_LEVEL", "INFO")
    logging.basicConfig(level=getattr(logging, log_level.upper(), logging.INFO))
    logger.info("Starting UCSFHPCAgent")
    server_main(log_level=log_level)


if __name__ == "__main__":
    main()
