from __future__ import annotations

import json
from pathlib import Path


def replay(horizon: int) -> dict:
    if horizon < 1:
        raise ValueError("horizon must be positive")
    return {
        "horizon": horizon,
        "finite_obstruction_registered": True,
        "universal_bridge": "OPEN",
        "terminal_theorem_verdict": None,
    }


if __name__ == "__main__":
    out = replay(30)
    Path("replay_output.json").write_text(json.dumps(out, indent=2), encoding="utf-8")
    print(json.dumps(out, indent=2))
