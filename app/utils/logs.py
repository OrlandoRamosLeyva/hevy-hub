import logging

import colorlog

from app.core.config import config


class OAuthAccessLogFilter(logging.Filter):
    """Do not log callback URLs containing one-time OAuth credentials."""

    def filter(self, record: logging.LogRecord) -> bool:
        return (
            "/oauth/callback" not in record.getMessage()
            and "/auth/hevy/callback" not in record.getMessage()
        )


def setup_logger():
    # Map string to logging constant
    log_level_map = {
        "DEBUG": logging.DEBUG,
        "INFO": logging.INFO,
        "WARNING": logging.WARNING,
        "ERROR": logging.ERROR,
        "CRITICAL": logging.CRITICAL,
    }
    log_level = log_level_map.get(config.LOG_LEVEL.upper(), logging.INFO)

    # Config handler colors
    formatter = colorlog.ColoredFormatter(
        "%(asctime)s %(log_color)s%(levelname)s%(reset)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
        log_colors={
            "DEBUG": "cyan",
            "INFO": "green",
            "WARNING": "yellow",
            "ERROR": "red",
            "CRITICAL": "red,bg_white",
        },
    )

    # Remove existing handlers to prevent duplicates
    root_logger = logging.getLogger()
    root_logger.setLevel(log_level)
    root_logger.handlers.clear()

    handler = colorlog.StreamHandler()
    handler.setFormatter(formatter)
    root_logger.addHandler(handler)

    for logger_name in ("uvicorn", "uvicorn.error", "uvicorn.access"):
        uvicorn_logger = logging.getLogger(logger_name)
        uvicorn_logger.handlers.clear()
        uvicorn_logger.addHandler(handler)
        uvicorn_logger.propagate = False

    for name in ("uvicorn.access", "gunicorn.access"):
        access_logger = logging.getLogger(name)
        if not any(isinstance(f, OAuthAccessLogFilter) for f in access_logger.filters):
            access_logger.addFilter(OAuthAccessLogFilter())

    # HTTP debug logs can include sensitive third-party response headers.
    for name in ("httpx", "httpcore"):
        logging.getLogger(name).setLevel(logging.WARNING)

    return root_logger
