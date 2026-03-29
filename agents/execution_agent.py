"""Execution time helpers for onboarding."""

import random


class ExecutionAgent:
    """Creates employee identifiers and assigns equipment."""

    def generate_id(self):
        """Return a random ID such as EMP1234."""
        number = random.randint(1000, 9999)
        return f"EMP{number}"

    def assign_laptop(self):
        """Pretend to assign a laptop to the employee."""
        return "Laptop Assigned"
