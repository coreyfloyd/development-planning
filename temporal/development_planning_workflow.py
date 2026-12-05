"""development-planning's Temporal ticket workflow, for the maintainer's own ticket runs.

The maintainer's Temporal worker service loads this module (``--source <checkout>/temporal --module
development_planning_workflow``). It is the shared ticket workflow from the maintainer's runtime with this
repository's check, the test suite CI runs. Releases are signed separately, so there is no deploy check step.
Installing or using the package never imports this module.
"""

from factory.temporal_workflows.repository import ticket_workflow

WORKFLOW_TYPE = "development-planning-ticket"
CHECK = ["uv", "run", "--with", "pytest", "python", "-m", "pytest", "-q", "-s", "tests"]

DevelopmentPlanningTicket, WORKFLOWS, ACTIVITIES, DELIVERY_ACTIVITIES, WAIT_ACTIVITIES, CONTROL_ACTIVITIES = (
    ticket_workflow(__name__, WORKFLOW_TYPE, check=CHECK, deploy_check=None))
