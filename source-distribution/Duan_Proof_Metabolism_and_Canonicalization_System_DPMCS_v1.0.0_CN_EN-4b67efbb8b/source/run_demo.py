from __future__ import annotations

import json
import shutil
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from dpmcs.analyzer import analyze_target
from dpmcs.renderer import (
    render_inventory_dashboard,
    render_packet_html,
    write_hash_ledger,
    write_inventory_csv,
    write_json,
    write_packet,
)
from dpmcs.verifier import verify_file


def build_demo() -> Path:
    output = ROOT / "demo_output"
    if output.exists():
        shutil.rmtree(output)
    output.mkdir(parents=True)

    inventory = json.loads((ROOT / "examples" / "duan_public_inventory.json").read_text(encoding="utf-8"))
    records = inventory["records"]
    write_json(output / "public_inventory.json", inventory)
    write_inventory_csv(records, output / "public_inventory.csv")
    render_inventory_dashboard(records, output / "index.html")

    source = {
        "packet_id": "twin-prime-tbcohc-pilot",
        "title": "Twin-Prime TBCOHC - public-metadata pilot",
        "public_source_scope": "metadata-derived demonstration; not the original packaged archive",
        "zip_only_root": True,
        "internal_claim": "Finite obstruction and internal semantic horizon relations are separated from the classical universal bridge.",
        "external_claim": "No unconditional classical twin-prime theorem verdict is produced.",
        "domain_obligation": "Instantiate the horizon law for every horizon in a scope-preserving classical number-theory bridge and pass independent reconstruction.",
        "core_move": "Treat (n,n+2) as one finite co-origin two-pole object and keep the finite-to-universal transfer obligation explicit.",
        "decisive_dependencies": [
            "finite registered prime bundle",
            "exact obstruction count",
            "self-certification before next-prime square",
            "unconditional all-horizon transport",
            "classical twin-prime scope fidelity"
        ],
        "required_carriers": [
            "native semantic packet",
            "classical number-theory statement",
            "residue diagram",
            "small-horizon executable replay",
            "finite-to-universal friction map",
            "20/50/90-minute talk pack"
        ],
        "reverse_tasks": [
            "reproduce the finite obstruction count on a new horizon",
            "identify exactly where finite replay stops",
            "restate the all-horizon obligation without importing a terminal verdict",
            "construct an independent dependency graph",
            "explain the bridge to a number theorist in a 50-minute talk"
        ],
        "success_conditions": [
            "finite and universal layers are never conflated",
            "an independent reviewer can reproduce the finite result",
            "the novelty-bearing horizon step is visually marked",
            "the external claim scope is preserved across carriers",
            "open obligations remain machine-readable"
        ],
        "preserved_openings": [
            "unconditional all-horizon law",
            "classical external certification",
            "independent review",
            "community digestion",
            "canonicalization"
        ],
        "status_vector": {
            "native_closure": "PARTIAL",
            "carrier_replay": "PARTIAL",
            "domain_bridge": "OPEN",
            "formal_carrier": "NOT_OBSERVED",
            "exposition": "PARTIAL",
            "friction_visibility": "CLOSED",
            "talk_reconstruction": "OPEN",
            "independent_review": "NOT_OBSERVED",
            "community_digestion": "OPEN",
            "canonicalization": "OPEN"
        },
        "ai_assistance_disclosure": "This D-PMCS prototype and demonstration were generated with AI assistance and are delivered for independent inspection.",
        "limitations": [
            "The pilot mirrors public README metadata and a synthetic local carrier; it does not inspect or validate the original ZIP package.",
            "The system records a digestion path, not a theorem verdict."
        ]
    }
    carrier = ROOT / "examples" / "pilot_twin_prime_carrier"
    packet = analyze_target(carrier, source)
    packet_path = write_packet(packet, output)
    render_packet_html(packet, output / "twin-prime-tbcohc-pilot.html")

    ok, errors = verify_file(packet_path)
    write_json(output / "verification.json", {"pass": ok, "errors": errors})

    open_bridges = [bridge for bridge in packet.to_dict()["open_bridges"]]
    write_json(output / "open_bridges.json", open_bridges)
    write_json(output / "friction_map.json", packet.to_dict()["friction_map"])

    reconstruction = packet.to_dict()["reconstruction_contract"]
    lines = ["# Reverse Reconstruction Contract / 逆向重构契约", "", f"## Core move / 核心动作\n\n{reconstruction['core_move']}", "", "## Reverse tasks / 逆向任务"]
    lines.extend(f"- {item}" for item in reconstruction["reverse_tasks"])
    lines.append("\n## Success conditions / 成功条件")
    lines.extend(f"- {item}" for item in reconstruction["success_conditions"])
    (output / "RECONSTRUCTION_CONTRACT.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    plan = """# Canonicalization Plan / 经典化计划

1. Explode the public ZIP into a stable browsable tree without deleting the release archive.
2. Publish the BPDP manifest and claim-layer table at repository root.
3. Add a friction map that distinguishes routine steps, novelty-bearing steps, and open bridges.
4. Add a minimal worked example and an independently generated example.
5. Prepare 20-, 50-, and 90-minute talk packs; record failed audience reconstructions.
6. Invite at least two independent domain reviewers and preserve all reports, including disagreement.
7. Produce a teaching note, exercise set, and prerequisite graph.
8. Promote a result toward canonicalization only after it is reused or reconstructed outside the authoring pipeline.
"""
    (output / "CANONICALIZATION_PLAN.md").write_text(plan, encoding="utf-8")

    write_hash_ledger(output, output / "INTEGRITY.sha256")
    return output


if __name__ == "__main__":
    output = build_demo()
    print(f"D-PMCS demo built at: {output}")
