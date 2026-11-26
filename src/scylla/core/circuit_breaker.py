# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
"""Circuit breaker pattern for external API calls.

This module re-exports from hephaestus.resilience.circuit_breaker for
backwards compatibility. Import directly from hephaestus.resilience for
new code.
"""

from hephaestus.resilience.circuit_breaker import (
    CircuitBreaker,
    CircuitBreakerOpenError,
    CircuitBreakerState,
    get_circuit_breaker,
    reset_all_circuit_breakers,
)

__all__ = [
    "CircuitBreaker",
    "CircuitBreakerOpenError",
    "CircuitBreakerState",
    "get_circuit_breaker",
    "reset_all_circuit_breakers",
]
