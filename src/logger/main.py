from .logger import setup_logging
from opentelemetry import trace
from .submain import add
import logging


tracer = trace.get_tracer("TEST")
logger = logging.getLogger(__name__)

if __name__ == "__main__":
    setup_logging()
    with tracer.start_as_current_span("WTF") as span:
        logger.info("STARTING MAIN")
        add(2, 3)
        raise NotImplementedError
