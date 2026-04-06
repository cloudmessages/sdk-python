from cloudmessages.models import CloudCommand
from cloudmessages.validators import validate_command

def test_validate_command_accepts_minimal_valid_command() -> None:
    command = CloudCommand(
        specversion="0.1",
        id="cmd-1",
        source="urn:test",
        type="com.cloudmessages.command",
        time="2026-04-06T12:00:00Z",
        commandname="CreateCustomer",
        operation="create",
        target="urn:service:test",
        data={}
    )
    assert validate_command(command) == []
