import os
import sys
import structlog
import logging

def configure_logger():
    """
    Configures and returns a structlog logger configured for the AI Engine.
    Outputs as structured JSON or human-readable format based on environment.
    """
    log_level = os.environ.get("LOG_LEVEL", "INFO").upper()

    # Basic logging configuration
    logging.basicConfig(
        format="%(message)s",
        stream=sys.stdout,
        level=getattr(logging, log_level, logging.INFO),
    )

    # Setup structlog
    structlog.configure(
        processors=[
            structlog.stdlib.add_log_level,
            structlog.stdlib.add_logger_name,
            structlog.processors.TimeStamper(fmt="iso"),
            structlog.processors.StackInfoRenderer(),
            structlog.processors.format_exc_info,
            structlog.dev.ConsoleRenderer(colors=True) if os.environ.get("ENVIRONMENT") != "production" else structlog.processors.JSONRenderer()
        ],
        context_class=dict,
        logger_factory=structlog.stdlib.LoggerFactory(),
        wrapper_class=structlog.stdlib.BoundLogger,
        cache_logger_on_first_use=True,
    )
    
    return structlog.get_logger()

# Singleton logger instance
logger = configure_logger()
logger.info("AI Engine logging system initialized.")
