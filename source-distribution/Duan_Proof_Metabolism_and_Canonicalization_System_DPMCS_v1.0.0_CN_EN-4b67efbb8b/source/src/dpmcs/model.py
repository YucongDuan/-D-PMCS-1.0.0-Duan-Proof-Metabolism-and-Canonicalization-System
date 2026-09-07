from __future__ import annotations

from dataclasses import dataclass, field, asdict
from enum import Enum
from typing import Any, Dict, List


class StageStatus(str, Enum):
    CLOSED = "CLOSED"
    PARTIAL = "PARTIAL"
    OPEN = "OPEN"
    NOT_OBSERVED = "NOT_OBSERVED"
    NOT_APPLICABLE = "NOT_APPLICABLE"


STAGE_KEYS = (
    "native_closure",
    "carrier_replay",
    "domain_bridge",
    "formal_carrier",
    "exposition",
    "friction_visibility",
    "talk_reconstruction",
    "independent_review",
    "community_digestion",
    "canonicalization",
)


@dataclass
class ArtifactRecord:
    path: str
    size_bytes: int
    sha256: str
    category: str
    container: str = "filesystem"


@dataclass
class FrictionItem:
    code: str
    severity: str
    title: str
    detail: str
    remedy: str
    evidence: List[str] = field(default_factory=list)


@dataclass
class OpenBridge:
    bridge_id: str
    source_layer: str
    target_layer: str
    obligation: str
    current_state: StageStatus = StageStatus.OPEN
    evidence_required: List[str] = field(default_factory=list)
    owner: str = "unassigned"


@dataclass
class ReconstructionContract:
    core_move: str
    decisive_dependencies: List[str]
    required_carriers: List[str]
    reverse_tasks: List[str]
    success_conditions: List[str]
    preserved_openings: List[str]


@dataclass
class ProofPacket:
    schema_version: str
    packet_id: str
    title: str
    source: Dict[str, Any]
    claim_layers: List[Dict[str, Any]]
    status_vector: Dict[str, StageStatus]
    artifacts: List[ArtifactRecord]
    friction_map: List[FrictionItem]
    open_bridges: List[OpenBridge]
    reconstruction_contract: ReconstructionContract
    provenance: Dict[str, Any]
    limitations: List[str]
    generated_at: str

    def to_dict(self) -> Dict[str, Any]:
        raw = asdict(self)
        raw["status_vector"] = {
            key: (value.value if isinstance(value, StageStatus) else value)
            for key, value in raw["status_vector"].items()
        }
        for bridge in raw["open_bridges"]:
            state = bridge.get("current_state")
            if isinstance(state, StageStatus):
                bridge["current_state"] = state.value
        return raw


def normalize_status_vector(data: Dict[str, Any]) -> Dict[str, StageStatus]:
    result: Dict[str, StageStatus] = {}
    for key in STAGE_KEYS:
        value = data.get(key, StageStatus.NOT_OBSERVED)
        if isinstance(value, StageStatus):
            result[key] = value
        else:
            result[key] = StageStatus(str(value))
    return result
