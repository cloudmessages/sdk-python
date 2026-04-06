from .models import CloudCommand, CloudQuery

def validate_command(command: CloudCommand) -> list[str]:
    missing: list[str] = []
    for field_name in ("specversion", "id", "source", "type", "time", "commandname", "operation", "target"):
        if not getattr(command, field_name):
            missing.append(field_name)
    return missing

def validate_query(query: CloudQuery) -> list[str]:
    missing: list[str] = []
    for field_name in ("specversion", "id", "source", "type", "time", "queryname", "target", "responsemode"):
        if not getattr(query, field_name):
            missing.append(field_name)
    return missing
