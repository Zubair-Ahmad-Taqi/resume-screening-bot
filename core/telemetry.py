from opentelemetry import trace, metrics
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.resources import SERVICE_NAME, Resource
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.exporter.jaeger.thrift import JaegerExporter
from opentelemetry.sdk.metrics import MeterProvider
from opentelemetry.sdk.metrics.export import ConsoleMetricExporter, PeriodicExportingMetricReader

def init_tracer(service_name="resume-screening-bot"):
    # Define the service resource
    resource = Resource(attributes={
        SERVICE_NAME: service_name
    })

    # Set tracer provider
    trace.set_tracer_provider(TracerProvider(resource=resource))
    tracer = trace.get_tracer(__name__)

    # Configure Jaeger exporter
    jaeger_exporter = JaegerExporter(
        agent_host_name="localhost",  # Jaeger agent host
        agent_port=6831,              # Jaeger UDP port
    )

    # Add span processor
    trace.get_tracer_provider().add_span_processor(
        BatchSpanProcessor(jaeger_exporter)
    )

    return tracer


def init_metrics():
    metrics.set_meter_provider(MeterProvider())
    meter = metrics.get_meter(__name__)

    # Example: export metrics to console (can switch to Prometheus/Jaeger OTEL collector later)
    exporter = ConsoleMetricExporter()
    reader = PeriodicExportingMetricReader(exporter, export_interval_millis=5000)
    metrics.get_meter_provider().start_pipeline(meter, exporter, 5)

    return meter
