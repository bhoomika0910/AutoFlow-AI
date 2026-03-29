"""Runs the full onboarding workflow using very small agents."""

try:
    # Allow imports when agents is treated as a package.
    from .data_agent import DataAgent
    from .execution_agent import ExecutionAgent
    from .verification_agent import VerificationAgent
    from .audit_agent import AuditAgent
except ImportError:
    # Fallback so the module can still run directly.
    from data_agent import DataAgent
    from execution_agent import ExecutionAgent
    from verification_agent import VerificationAgent
    from audit_agent import AuditAgent


class OrchestratorAgent:
    """Calls each agent in order and records every step."""

    def __init__(self):
        self.data_agent = DataAgent()
        self.execution_agent = ExecutionAgent()
        self.verification_agent = VerificationAgent()
        self.audit_agent = AuditAgent()

    def run(self, data):
        """Execute the onboarding flow and return its result."""
        processed_data = data.copy()
        self.audit_agent.log("start", "Starting onboarding workflow", "SUCCESS")

        try:
            processed_data = self.data_agent.validate(processed_data)
            self.audit_agent.log("validate", "Validated employee data", "SUCCESS")
        except Exception as error:
            # Log the failure and return immediately if validation breaks.
            self.audit_agent.log("validate", f"Validation error: {error}", "FAIL")
            return {"success": False, "data": processed_data}

        processed_data["employee_id"] = self.execution_agent.generate_id()
        self.audit_agent.log("generate_id", "Generated employee ID", "SUCCESS")

        processed_data["laptop_status"] = self.execution_agent.assign_laptop()
        self.audit_agent.log("assign_laptop", "Assigned laptop", "SUCCESS")

        is_verified = self.verification_agent.verify(processed_data)
        verify_status = "SUCCESS" if is_verified else "FAIL"
        self.audit_agent.log("verify", "Verified onboarding data", verify_status)

        final_status = "SUCCESS" if is_verified else "FAIL"
        self.audit_agent.log("complete", "Workflow finished", final_status)

        return {"success": is_verified, "data": processed_data}


if __name__ == "__main__":
    # Simple manual run to show how the orchestrator works.
    sample_data = {"name": "Sample Employee", "email": ""}
    orchestrator = OrchestratorAgent()
    result = orchestrator.run(sample_data)
    print(result)
