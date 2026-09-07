from __future__ import annotations

import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Iterable, List, Tuple

from .model import (
    FrictionItem,
    OpenBridge,
    ProofPacket,
    ReconstructionContract,
    StageStatus,
    STAGE_KEYS,
    normalize_status_vector,
)
from .scanner import artifact_summary, detect_zip_monolith, find_readme_text, scan_target


BOUNDARY_PATTERNS = [
    r"does not (?:claim|certify|prove)",
    r"not (?:a|the) (?:classical|machine|external)",
    r"remains (?:open|unsolved)",
    r"external (?:certification|frontier|bridge)",
    r"internal (?:closure|proof|theorem)",
    r"finite .* do(?:es)? not",
]

FRICTION_PATTERNS = [
    r"open bridge",
    r"unconditional",
    r"independent",
    r"fidelity",
    r"instantiation",
    r"compactness",
    r"continuum",
    r"novel",
    r"new universal law",
    r"not observed",
]


def _extract_sentences(text: str, patterns: Iterable[str], limit: int = 8) -> List[str]:
    if not text:
        return []
    compact = re.sub(r"\s+", " ", text)
    sentences = re.split(r"(?<=[.!?。！？])\s+", compact)
    results: List[str] = []
    for sentence in sentences:
        if any(re.search(pattern, sentence, re.IGNORECASE) for pattern in patterns):
            results.append(sentence.strip())
            if len(results) >= limit:
                break
    return results


def _status_from_evidence(summary: Dict[str, int], readme: str, declared: Dict[str, Any] | None) -> Dict[str, StageStatus]:
    if declared and declared.get("status_vector"):
        return normalize_status_vector(declared["status_vector"])

    lower = readme.lower()
    status = {key: StageStatus.NOT_OBSERVED for key in STAGE_KEYS}
    if "internal" in lower and ("closure" in lower or "proof" in lower):
        status["native_closure"] = StageStatus.PARTIAL
    if summary.get("source", 0) or summary.get("verification", 0) or summary.get("certificate-or-proof", 0):
        status["carrier_replay"] = StageStatus.PARTIAL
    if "external" in lower and ("bridge" in lower or "certification" in lower or "frontier" in lower):
        status["domain_bridge"] = StageStatus.OPEN
    if summary.get("formal-proof", 0):
        status["formal_carrier"] = StageStatus.PARTIAL
    if summary.get("documentation", 0) or summary.get("readme", 0):
        status["exposition"] = StageStatus.PARTIAL
    if _extract_sentences(readme, FRICTION_PATTERNS):
        status["friction_visibility"] = StageStatus.PARTIAL
    return status


def _build_friction(records, readme: str, warnings: List[str], source: Dict[str, Any]) -> List[FrictionItem]:
    summary = artifact_summary(records)
    items: List[FrictionItem] = []
    if detect_zip_monolith(records) or source.get("zip_only_root"):
        items.append(
            FrictionItem(
                code="F-ZIP-MONOLITH",
                severity="HIGH",
                title="Monolithic archive blocks line-level digestion",
                detail="The visible delivery is concentrated in an archive rather than an exploded, browsable tree. Reviewers cannot search, cite, diff, comment, or reuse components efficiently.",
                remedy="Publish an exploded mirror with stable paths, manifests, tests, reports, certificates, and per-file hashes while retaining the release archive.",
                evidence=["root archive observed"],
            )
        )
    if not summary.get("formal-proof", 0):
        items.append(
            FrictionItem(
                code="F-FORMAL-CARRIER-UNOBSERVED",
                severity="MEDIUM",
                title="No independently replayable formal carrier observed",
                detail="No Lean/Rocq/Isabelle/Agda-style artifact was observed in the scanned carrier. This is not a correctness judgment; it means that one optional verification carrier is absent or not exposed.",
                remedy="Where feasible, add a scoped formalization of the bridge lemmas or a machine-checkable interface contract, without treating it as the sole semantic judge.",
                evidence=["formal-proof file count = 0"],
            )
        )
    boundary = _extract_sentences(readme, BOUNDARY_PATTERNS)
    if boundary:
        items.append(
            FrictionItem(
                code="F-BOUNDARY-VISIBLE",
                severity="POSITIVE",
                title="Internal and external result layers are explicitly separated",
                detail="The public description preserves a boundary between internal semantic/structural closure and external field certification.",
                remedy="Retain this separation and promote it into a machine-readable open-bridge ledger.",
                evidence=boundary,
            )
        )
    else:
        items.append(
            FrictionItem(
                code="F-BOUNDARY-IMPLICIT",
                severity="HIGH",
                title="Internal/external boundary not explicitly observed",
                detail="The public carrier does not visibly separate internal closure, finite demonstrations, domain instantiation, independent review, and community acceptance.",
                remedy="Add a claim-layer table and open-bridge ledger at repository root.",
                evidence=[],
            )
        )
    if not summary.get("image", 0):
        items.append(
            FrictionItem(
                code="F-VISUAL-ABSENT",
                severity="MEDIUM",
                title="No visual dependency map observed",
                detail="Complex proof objects are harder to digest without diagrams that distinguish routine dependencies, the novelty kernel, and open interfaces.",
                remedy="Add a one-page dependency map, friction map, and carrier correspondence diagram.",
                evidence=["image file count = 0"],
            )
        )
    if not summary.get("structured-data", 0):
        items.append(
            FrictionItem(
                code="F-MACHINE-INDEX-ABSENT",
                severity="MEDIUM",
                title="No structured public index observed",
                detail="Without a JSON/CSV manifest, downstream tools must infer claims, dependencies, and statuses from prose.",
                remedy="Publish a BPDP manifest conforming to the included schema.",
                evidence=["structured-data file count = 0"],
            )
        )
    for warning in warnings:
        items.append(
            FrictionItem(
                code="F-SCAN-WARNING",
                severity="HIGH",
                title="Carrier scan warning",
                detail=warning,
                remedy="Repair the package path or archive structure and rerun the scanner.",
                evidence=[warning],
            )
        )
    return items


def _default_contract(title: str, source: Dict[str, Any], readme: str) -> ReconstructionContract:
    friction_sentences = _extract_sentences(readme, FRICTION_PATTERNS, limit=5)
    return ReconstructionContract(
        core_move=source.get("core_move") or f"Recover the decisive relation claimed by {title} without relying on the title or a terminal verdict.",
        decisive_dependencies=source.get("decisive_dependencies") or [
            "native object and scope registration",
            "novelty kernel",
            "domain fidelity bridge",
            "preserved open obligations",
        ],
        required_carriers=source.get("required_carriers") or [
            "native semantic packet",
            "field-specific statement",
            "dependency graph",
            "minimal worked example",
            "executable replay or certificate",
            "20/50/90-minute exposition outline",
        ],
        reverse_tasks=source.get("reverse_tasks") or [
            "reconstruct the claim scope from the packet",
            "identify the exact novelty-bearing step",
            "state which bridge remains open",
            "replay the executable carrier",
            "produce one independent example not copied from the source",
        ],
        success_conditions=source.get("success_conditions") or [
            "an independent reviewer recovers the decisive obligation",
            "routine and difficult steps remain visibly distinct",
            "no open bridge is silently converted into closure",
            "the reconstructed scope matches the published scope",
        ],
        preserved_openings=source.get("preserved_openings") or friction_sentences or [
            "external field certification remains separate",
            "community digestion and canonicalization remain open",
        ],
    )


def analyze_target(target: Path, source: Dict[str, Any] | None = None) -> ProofPacket:
    source = dict(source or {})
    records, warnings = scan_target(target)
    readme = find_readme_text(target)
    title = source.get("title") or target.stem
    packet_id = source.get("packet_id") or re.sub(r"[^a-zA-Z0-9]+", "-", title).strip("-").lower()[:72]
    status_vector = _status_from_evidence(artifact_summary(records), readme, source)
    friction = _build_friction(records, readme, warnings, source)

    open_bridges_data = source.get("open_bridges") or [
        {
            "bridge_id": "BR-DOMAIN",
            "source_layer": "native/internal",
            "target_layer": "external mathematical domain",
            "obligation": source.get("domain_obligation") or "Provide a faithful, independently reviewable instantiation of the native relation in the claimed external domain.",
            "current_state": "OPEN",
            "evidence_required": ["scope-preserving translation", "independent reconstruction", "domain expert review"],
            "owner": "unassigned",
        },
        {
            "bridge_id": "BR-CANON",
            "source_layer": "published artifact",
            "target_layer": "community canonical knowledge",
            "obligation": "Produce a stable exposition, teaching path, dependency map, and successor use cases accepted by an independent community.",
            "current_state": "OPEN",
            "evidence_required": ["talk reconstruction", "independent review", "reuse in new work", "textbook-ready account"],
            "owner": "unassigned",
        },
    ]
    open_bridges = [
        OpenBridge(
            bridge_id=item["bridge_id"],
            source_layer=item["source_layer"],
            target_layer=item["target_layer"],
            obligation=item["obligation"],
            current_state=StageStatus(item.get("current_state", "OPEN")),
            evidence_required=list(item.get("evidence_required", [])),
            owner=item.get("owner", "unassigned"),
        )
        for item in open_bridges_data
    ]

    claim_layers = source.get("claim_layers") or [
        {
            "layer": "carrier observation",
            "state": "observed",
            "claim": f"{len(records)} artifacts were scanned from the supplied carrier.",
        },
        {
            "layer": "internal/native result",
            "state": "declared or partially observed",
            "claim": source.get("internal_claim") or "The package declares an internal semantic or structural result.",
        },
        {
            "layer": "external mathematical result",
            "state": "open unless independently established",
            "claim": source.get("external_claim") or "No external theorem verdict is produced by D-PMCS.",
        },
    ]

    return ProofPacket(
        schema_version="1.0.0",
        packet_id=packet_id,
        title=title,
        source={
            **source,
            "target": str(target),
            "artifact_summary": artifact_summary(records),
            "readme_boundary_evidence": _extract_sentences(readme, BOUNDARY_PATTERNS),
            "readme_friction_evidence": _extract_sentences(readme, FRICTION_PATTERNS),
            "scan_warnings": warnings,
        },
        claim_layers=claim_layers,
        status_vector=status_vector,
        artifacts=records,
        friction_map=friction,
        open_bridges=open_bridges,
        reconstruction_contract=_default_contract(title, source, readme),
        provenance={
            "ai_assistance_disclosure": source.get("ai_assistance_disclosure", "not supplied"),
            "public_source_scope": source.get("public_source_scope", "supplied carrier only"),
            "hash_algorithm": "SHA-256",
            "generated_by": "D-PMCS 1.0.0",
        },
        limitations=[
            "D-PMCS does not certify mathematical truth or falsity.",
            "A structural or replay pass is not community acceptance or canonicalization.",
            "Natural-language exposition and formal proof assistants are optional carriers, not universal semantic sovereigns.",
            "External domain claims require their own faithful bridge and independent review.",
        ] + list(source.get("limitations", [])),
        generated_at=datetime.now(timezone.utc).replace(microsecond=0).isoformat(),
    )


def packet_from_inventory_record(record: Dict[str, Any], carrier_dir: Path) -> ProofPacket:
    target = carrier_dir
    return analyze_target(target, source=record)
