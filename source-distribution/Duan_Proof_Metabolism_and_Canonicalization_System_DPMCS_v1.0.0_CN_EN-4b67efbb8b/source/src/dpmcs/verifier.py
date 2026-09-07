from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List, Tuple

from .model import STAGE_KEYS, StageStatus


REQUIRED_TOP_LEVEL = {
    "schema_version",
    "packet_id",
    "title",
    "source",
    "claim_layers",
    "status_vector",
    "artifacts",
    "friction_map",
    "open_bridges",
    "reconstruction_contract",
    "provenance",
    "limitations",
    "generated_at",
}


def verify_packet(data: Dict[str, Any]) -> Tuple[bool, List[str]]:
    errors: List[str] = []
    missing = sorted(REQUIRED_TOP_LEVEL - set(data))
    if missing:
        errors.append("missing top-level keys: " + ", ".join(missing))
    vector = data.get("status_vector", {})
    missing_stages = [key for key in STAGE_KEYS if key not in vector]
    if missing_stages:
        errors.append("missing status stages: " + ", ".join(missing_stages))
    allowed = {item.value for item in StageStatus}
    for key, value in vector.items():
        if key in STAGE_KEYS and value not in allowed:
            errors.append(f"invalid stage status {key}={value}")
    packet_id = data.get("packet_id", "")
    if not isinstance(packet_id, str) or not packet_id.strip():
        errors.append("packet_id must be a non-empty string")
    if "verdict" in data:
        errors.append("terminal verdict field is not permitted")
    for bridge in data.get("open_bridges", []):
        if not bridge.get("bridge_id"):
            errors.append("open bridge missing bridge_id")
        if bridge.get("current_state") not in allowed:
            errors.append(f"open bridge {bridge.get('bridge_id')} has invalid current_state")
    contract = data.get("reconstruction_contract", {})
    for key in ("core_move", "decisive_dependencies", "required_carriers", "reverse_tasks", "success_conditions", "preserved_openings"):
        if key not in contract:
            errors.append(f"reconstruction_contract missing {key}")
    return not errors, errors


def verify_file(path: Path) -> Tuple[bool, List[str]]:
    data = json.loads(path.read_text(encoding="utf-8"))
    return verify_packet(data)
