class ServiceError(Exception):
    """Base class for recoverable external-service errors."""


class NoImagesFoundError(ServiceError):
    """Raised when Unsplash returns no usable image results."""


class StoryGenerationError(ServiceError):
    """Raised when Gemini returns an invalid or empty story."""


class ExternalAPIError(ServiceError):
    """Raised when an external API request fails."""
