import logging
from opentelemetry import trace
from .meter import counter

tracer = trace.get_tracer(__name__)
logger = logging.getLogger(__name__)


def add(a: int, b: int) -> int:
    result = a + b
    with tracer.start_as_current_span("add_function"):
        logger.info(f"Result: {result}")
        counter.add(1, {"add.value": result})
    logger.error("This is a test error message.")
    return result
