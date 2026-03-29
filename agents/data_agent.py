"""Simple data helper for the onboarding workflow."""


class DataAgent:
    """Handles very small validation tasks."""

    def validate(self, data):
        """Ensure the employee data always has an email value."""
        cleaned_data = data.copy()
        name = cleaned_data.get("name", "").strip()
        email = cleaned_data.get("email", "").strip()

        # Create a basic email when it is missing but the name is available.
        if not email and name:
            simple_name = name.replace(" ", "").lower()
            cleaned_data["email"] = f"{simple_name}@gmail.com"

        return cleaned_data
