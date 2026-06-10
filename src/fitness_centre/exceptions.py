"""Domain-specific exceptions for the Fitness Centre application.

Using dedicated exception types (instead of bare ``Exception``) lets the CLI
layer present clean, user-friendly error states while keeping tracebacks
meaningful for developers.
"""

from __future__ import annotations


class FitnessCentreError(Exception):
    """Base class for all application errors."""


class ConfigError(FitnessCentreError):
    """Raised when configuration is missing or invalid."""


class DatabaseError(FitnessCentreError):
    """Raised when a database operation fails."""


class AuthenticationError(FitnessCentreError):
    """Raised when login credentials are invalid."""


class ValidationError(FitnessCentreError):
    """Raised when user-supplied input fails validation."""


class DuplicateRecordError(DatabaseError):
    """Raised when inserting a record that violates a uniqueness constraint."""
