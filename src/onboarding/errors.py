"""Custom error hierarchy for Customer Onboarding.

The hierarchy lets callers distinguish recoverable problems (bad input,
invalid state transitions) from fatal/internal ones:

- ``ValidationError`` / ``InvalidStateTransitionError`` are recoverable —
  the caller can fix the input or retry with a different state.
- ``OnboardingInternalError`` signals an unexpected failure that should not be
  swallowed.
"""


class OnboardingError(Exception):
    """Base class for all Customer Onboarding errors."""


class ValidationError(OnboardingError, ValueError):
    """Recoverable: input failed domain validation."""


class NotFoundError(OnboardingError):
    """Recoverable: a referenced entity does not exist."""


class InvalidStateTransitionError(OnboardingError):
    """Recoverable: an operation is not allowed in the current state."""


class OnboardingInternalError(OnboardingError):
    """Fatal: an unexpected internal failure."""


class LLMError(OnboardingError):
    """Base class for LLM call failures."""


class LLMProviderError(LLMError):
    """The model provider call failed or returned an unusable response."""


class LLMTimeoutError(LLMError):
    """The model provider call exceeded the configured timeout."""


class LLMInvalidOutputError(LLMError):
    """The model output failed schema validation after all retries."""


class LLMCostCapExceededError(LLMError):
    """A model call exceeded the configured per-call cost cap."""
