from opentelemetry import metrics

meter = metrics.get_meter("my-application-meter", "1.0.0")
counter = meter.create_counter(
    name="addition_result",
    description="The result of the addition operation",
)