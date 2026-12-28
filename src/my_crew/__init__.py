"""my_crew package initialization.

Telemetry is initialized here so it runs before ``crewai`` is imported,
whether the crew is started via ``main.py`` (local CLI) or by CrewAI Cloud
(AMP) importing ``my_crew.crew`` directly.
"""

import os
from dotenv import load_dotenv

# In local runs, the project's .env wins over machine-wide variables.
# In CrewAI Cloud there is no committed .env file, so injected env vars apply.
load_dotenv(override=True)

_otel_started = False
if os.getenv("OTEL_EXPORTER_OTLP_ENDPOINT") and not _otel_started:
    import openlit

    # Stratos stores traces only; disabling metrics/events avoids 404 logs on
    # /v1/metrics and /v1/logs.
    openlit.init(disable_metrics=True, disable_events=True)
    _otel_started = True
