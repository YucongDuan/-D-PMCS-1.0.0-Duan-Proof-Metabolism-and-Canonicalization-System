from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path

from .analyzer import analyze_target
from .renderer import render_packet_html, write_packet
from .scanner import safe_explode_zip
from .verifier import verify_file


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="dpmcs", description="Duan Proof Metabolism and Canonicalization System")
    sub = parser.add_subparsers(dest="command", required=True)

    scan = sub.add_parser("scan", help="scan a directory or ZIP and produce a BPDP packet")
    scan.add_argument("target", type=Path)
    scan.add_argument("--out", type=Path, default=Path("build"))
    scan.add_argument("--title")

    verify = sub.add_parser("verify", help="validate a BPDP JSON packet")
    verify.add_argument("packet", type=Path)

    explode = sub.add_parser("explode", help="safely explode a ZIP into a reviewable tree")
    explode.add_argument("archive", type=Path)
    explode.add_argument("--out", type=Path, required=True)

    dashboard = sub.add_parser("dashboard", help="render an HTML view for a BPDP packet")
    dashboard.add_argument("packet", type=Path)
    dashboard.add_argument("--out", type=Path, required=True)

    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.command == "scan":
        packet = analyze_target(args.target, {"title": args.title} if args.title else None)
        packet_path = write_packet(packet, args.out)
        html_path = args.out / f"{packet.packet_id}.html"
        render_packet_html(packet, html_path)
        print(packet_path)
        print(html_path)
        return 0
    if args.command == "verify":
        ok, errors = verify_file(args.packet)
        if ok:
            print("PASS: schema and non-terminal-status checks succeeded")
            return 0
        for error in errors:
            print("ERROR:", error, file=sys.stderr)
        return 2
    if args.command == "explode":
        files = safe_explode_zip(args.archive, args.out)
        print(f"extracted {len(files)} files to {args.out}")
        return 0
    if args.command == "dashboard":
        from .model import ProofPacket, StageStatus, FrictionItem, OpenBridge, ReconstructionContract, ArtifactRecord
        raw = json.loads(args.packet.read_text(encoding="utf-8"))
        packet = ProofPacket(
            schema_version=raw["schema_version"], packet_id=raw["packet_id"], title=raw["title"], source=raw["source"], claim_layers=raw["claim_layers"],
            status_vector={k: StageStatus(v) for k,v in raw["status_vector"].items()},
            artifacts=[ArtifactRecord(**x) for x in raw["artifacts"]],
            friction_map=[FrictionItem(**x) for x in raw["friction_map"]],
            open_bridges=[OpenBridge(**{**x, "current_state": StageStatus(x["current_state"])}) for x in raw["open_bridges"]],
            reconstruction_contract=ReconstructionContract(**raw["reconstruction_contract"]), provenance=raw["provenance"], limitations=raw["limitations"], generated_at=raw["generated_at"]
        )
        render_packet_html(packet, args.out)
        print(args.out)
        return 0
    return 1
