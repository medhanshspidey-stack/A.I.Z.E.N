"""External-framework subprocess backends (Hermes Agent, OpenClaw)."""

from aizen.evals.backends.external.hermes_agent import HermesBackend
from aizen.evals.backends.external.openclaw import OpenClawBackend

__all__ = ["HermesBackend", "OpenClawBackend"]
