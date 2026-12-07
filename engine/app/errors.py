"""Safe, user-facing errors raised by translation providers and the pipeline."""


class EngineError(Exception):
    """Base class for expected translation-engine failures."""


class ConfigurationError(EngineError):
    """A required provider credential or setting is missing."""


class ProviderError(EngineError):
    """An external provider did not complete the requested operation."""


class AudioValidationError(EngineError):
    """Audio input is not in the prototype's supported format."""
