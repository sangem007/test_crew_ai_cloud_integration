from crewai.tools import tool

@tool("Check Ticket Status")
def check_ticket_status(ticket_id: str) -> str:
    """Checks the live status and assigned team for an IT support ticket ID."""
    mock_tickets = {
        "INC-1042": "Status: Pending Approval | Team: LTTS IT Support",
        "INC-2088": "Status: Resolved | Team: Cloud Ops",
    }
    return mock_tickets.get(
        ticket_id.upper(),
        f"Ticket {ticket_id} was not found in the system.",
    )
