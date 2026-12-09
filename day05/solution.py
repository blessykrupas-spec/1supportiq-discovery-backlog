def _is_non_empty(value) -> bool:
    if value is None:
        return False
    if isinstance(value, str):
        return value.strip() != ""
    if isinstance(value, (list, dict, tuple, set)):
        return len(value) > 0
    return True


def is_valid(ticket, contract) -> bool:
    if not isinstance(ticket, dict) or not isinstance(contract, dict):
        return False

    required_fields = contract.get("required", [])
    for field in required_fields:
        if field not in ticket or not _is_non_empty(ticket[field]):
            return False

    allowed_categories = contract.get("category", [])
    if ticket.get("category") not in allowed_categories:
        return False

    allowed_priorities = contract.get("priority", [])
    if ticket.get("priority") not in allowed_priorities:
        return False

    return True


def validate_tickets(tickets, contract):
    valid_ids = []
    quarantined_ids = []

    for ticket in tickets:
        raw_id = ticket.get("id") if isinstance(ticket, dict) else None
        ticket_id = raw_id if _is_non_empty(raw_id) else "<no-id>"

        if is_valid(ticket, contract):
            valid_ids.append(ticket_id)
        else:
            quarantined_ids.append(ticket_id)

    return sorted(valid_ids), sorted(quarantined_ids)
