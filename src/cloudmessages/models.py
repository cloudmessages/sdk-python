from dataclasses import dataclass, field
from typing import Any

@dataclass
class CloudCommand:
    specversion: str
    id: str
    source: str
    type: str
    time: str
    commandname: str
    operation: str
    target: str
    data: dict[str, Any] = field(default_factory=dict)

@dataclass
class CloudQuery:
    specversion: str
    id: str
    source: str
    type: str
    time: str
    queryname: str
    target: str
    responsemode: str
    data: dict[str, Any] = field(default_factory=dict)

@dataclass
class CloudCommandResponse:
    specversion: str
    id: str
    source: str
    type: str
    time: str
    commandid: str
    status: str
    result: dict[str, Any] = field(default_factory=dict)

@dataclass
class CloudQueryResult:
    specversion: str
    id: str
    source: str
    type: str
    time: str
    queryid: str
    status: str
    data: dict[str, Any] = field(default_factory=dict)
