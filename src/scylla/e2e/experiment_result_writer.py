# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
"""Back-compat shim — experiment_result_writer moved to scylla.persistence in #1940."""

from scylla.persistence.experiment_result_writer import (
    ExperimentResultWriter as ExperimentResultWriter,
)
