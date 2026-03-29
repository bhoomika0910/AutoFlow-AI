"""Verification helper for onboarding results."""


class VerificationAgent:
    """Confirms that all collected values are present."""

    def verify(self, data):
        """Return True only when every value is filled in."""
        for value in data.values():
            if value is None:
                return False

            if isinstance(value, str):
                if not value.strip():
                    return False
            else:
                if str(value).strip() == "":
                    return False

        return True
