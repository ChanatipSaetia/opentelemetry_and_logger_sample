import logging
from colorama import Fore, Style, init as colorama_init
from opentelemetry import trace
import os

if not os.path.exists("log"):
    os.makedirs("log")
colorama_init(autoreset=True)


class OTelSpanEventHandler(logging.Handler):
    """
    Logging handler that adds log records as events to the current OpenTelemetry span.
    """

    def emit(self, record: logging.LogRecord) -> None:
        span = trace.get_current_span()
        span.set_status(
            trace.Status(trace.StatusCode.ERROR)
            if record.levelno >= logging.ERROR
            else trace.Status(trace.StatusCode.UNSET)
        )
        if span and getattr(span, "is_recording", lambda: False)():
            # Add log record as an event to the current span
            span.add_event(
                name=self.format(record),
                attributes={
                    "logger.name": record.name,
                    "log.message": self.format(record),
                    "log.level": record.levelname,
                    "log.module": record.module,
                    "log.funcName": record.funcName,
                    "log.lineno": record.lineno,
                    "log.pathname": record.pathname,
                },
            )


class ColorFormatter(logging.Formatter):
    COLORS = {
        "DEBUG": Fore.CYAN,
        "INFO": Fore.GREEN,
        "WARNING": Fore.YELLOW,
        "ERROR": Fore.RED,
        "CRITICAL": Fore.MAGENTA + Style.BRIGHT,
    }
    TIME_COLOR = Fore.BLUE
    from typing import Literal

    def __init__(
        self,
        fmt: str | None = None,
        datefmt: str | None = None,
        style: Literal["%", "{", '"'] = "%",
        with_color: bool = True,
    ):
        super().__init__(fmt, datefmt, style)  # type: ignore
        self.with_color = with_color

    def format(self, record: logging.LogRecord) -> str:
        if self.with_color:
            color = self.COLORS.get(record.levelname, "")
            record.colored_levelname = f"{color}{record.levelname}{Style.RESET_ALL}"
        else:
            record.colored_levelname = record.levelname
        # Get current span context
        trace_id_str = record.otelTraceID  # type: ignore
        span_id_str = record.otelSpanID  # type: ignore
        if self.with_color:
            record.trace_id = f"{Fore.MAGENTA}{trace_id_str}{Style.RESET_ALL}"
            record.span_id = f"{Fore.YELLOW}{span_id_str}{Style.RESET_ALL}"
        else:
            record.trace_id = trace_id_str
            record.span_id = span_id_str
        return super().format(record)


def setup_logging():
    # File handler without color
    file_handler = logging.FileHandler("log/app.log")
    file_handler.setFormatter(
        ColorFormatter(
            "%(asctime)s - %(levelname)s - %(message)s - [trace_id=%(trace_id)s span_id=%(span_id)s]",
            with_color=False,
        )
    )

    # OpenTelemetry span event handler (no color, minimal format)
    otel_handler = OTelSpanEventHandler()
    otel_handler.setFormatter(
        ColorFormatter(
            "%(message)s",
            with_color=False,
        )
    )

    # Console handler with color
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(
        ColorFormatter(
            f'{Fore.BLUE}%(asctime)s{Style.RESET_ALL} - %(colored_levelname)s - %(message)s - [trace_id="%(trace_id)s" span_id="%(span_id)s"]',
            with_color=True,
        )
    )
    log_level = os.environ.get("LOG_LEVEL", "INFO").upper()
    logging.basicConfig(
        level=log_level,  # Set the default log level
        handlers=[
            file_handler,
            console_handler,
            otel_handler,
        ],  # Ensure output goes to console and span events
    )
