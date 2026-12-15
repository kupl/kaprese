import logging
import os
from collections.abc import Generator
from contextlib import contextmanager
from pathlib import Path
from typing import Literal

from rich.logging import RichHandler

from kaprese.utils.console import console

FORMAT = "%(message)s"
DATE_FORMAT = "[%X]"

_DEFAULT_LOG_LEVEL = "WARNING"
_raw_log_level = os.environ.get("LOG_LEVEL", _DEFAULT_LOG_LEVEL)
_log_level = _raw_log_level.upper()
if _log_level not in logging.getLevelNamesMapping():
    _log_level = _DEFAULT_LOG_LEVEL

_handler = RichHandler(
    console=console,
    show_path=_log_level == "DEBUG",
)
_handler.setFormatter(logging.Formatter(fmt=FORMAT, datefmt=DATE_FORMAT))

logger = logging.getLogger("kaprese")
logger.addHandler(_handler)
logger.setLevel(_log_level)
if _log_level != _raw_log_level.upper():
    logger.warning(
        'Unknown LOG_LEVEL "%s", falling back to %s', _raw_log_level, _DEFAULT_LOG_LEVEL
    )


@contextmanager
def enable_filelogging(
    path: Path | str,
    *,
    mode: Literal["w"] | Literal["a"] = "w",
) -> Generator[None, None, None]:
    handler = logging.FileHandler(path, mode=mode)
    handler.setFormatter(
        logging.Formatter(
            fmt=f"%(asctime)-10s %(levelname)-8s {FORMAT}", datefmt=DATE_FORMAT
        )
    )
    handler.setLevel("INFO" if _log_level != "DEBUG" else _log_level)
    logger.addHandler(handler)
    try:
        yield
    finally:
        logger.removeHandler(handler)
        handler.close()
