from __future__ import annotations

if __package__:
    from ._ui_presentation import localize_html as _ui_localize_html
else:
    from _ui_presentation import localize_html as _ui_localize_html


import csv
import hashlib
import html
import json
from pathlib import Path
from typing import Any, Dict, Iterable, List

from .model import ProofPacket, STAGE_KEYS


STATUS_LABELS = {
    "CLOSED": ("Closed", "已闭合"),
    "PARTIAL": ("Partial", "部分"),
    "OPEN": ("Open", "开放"),
    "NOT_OBSERVED": ("Not observed", "未观察"),
    "NOT_APPLICABLE": ("N/A", "不适用"),
}


def write_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(_ui_localize_html(json.dumps(data, ensure_ascii=False, indent=2) + "\n"), encoding="utf-8")


def write_packet(packet: ProofPacket, output_dir: Path) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    path = output_dir / f"{packet.packet_id}.bpdp.json"
    write_json(path, packet.to_dict())
    return path


def render_packet_html(packet: ProofPacket, output_path: Path) -> None:
    data = packet.to_dict()
    status_cells = "".join(
        f"<div class='stage {html.escape(data['status_vector'][key].lower())}'><b>{html.escape(key.replace('_',' ').title())}</b><span>{html.escape(data['status_vector'][key])}</span></div>"
        for key in STAGE_KEYS
    )
    claims = "".join(
        f"<tr><td>{html.escape(str(item.get('layer','')))}</td><td>{html.escape(str(item.get('state','')))}</td><td>{html.escape(str(item.get('claim','')))}</td></tr>"
        for item in data["claim_layers"]
    )
    frictions = "".join(
        "<article class='card'><div class='badge'>{}</div><h3>{}</h3><p>{}</p><p><b>Remedy / 修复:</b> {}</p></article>".format(
            html.escape(item["severity"]), html.escape(item["title"]), html.escape(item["detail"]), html.escape(item["remedy"])
        )
        for item in data["friction_map"]
    )
    bridges = "".join(
        f"<tr><td>{html.escape(item['bridge_id'])}</td><td>{html.escape(item['source_layer'])}</td><td>{html.escape(item['target_layer'])}</td><td>{html.escape(item['current_state'])}</td><td>{html.escape(item['obligation'])}</td></tr>"
        for item in data["open_bridges"]
    )
    limitations = "".join(f"<li>{html.escape(item)}</li>" for item in data["limitations"])
    artifacts = "".join(
        f"<tr><td><code>{html.escape(item['path'])}</code></td><td>{html.escape(item['category'])}</td><td>{item['size_bytes']}</td><td><code>{item['sha256'][:16]}…</code></td></tr>"
        for item in data["artifacts"][:200]
    )
    doc = f"""<!doctype html>
<html lang='en'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>
<title>{html.escape(packet.title)} - D-PMCS</title>
<style>
:root{{--ink:#172436;--muted:#607085;--paper:#f5f7fb;--card:#fff;--accent:#0a6d79;--gold:#a66a1f;--open:#9b3f46;--partial:#b17c18;--closed:#27734b;}}
*{{box-sizing:border-box}}body{{margin:0;font:15px/1.55 Inter,system-ui,-apple-system,'Segoe UI',sans-serif;color:var(--ink);background:var(--paper)}}
header{{padding:48px max(6vw,28px);background:linear-gradient(125deg,#10283b,#0a6d79 62%,#a66a1f);color:white}}header h1{{max-width:1050px;margin:0 0 8px;font-size:clamp(28px,4vw,54px)}}header p{{max-width:920px;opacity:.9}}
main{{max-width:1220px;margin:auto;padding:28px}}h2{{margin-top:44px;border-bottom:2px solid #d9e2eb;padding-bottom:8px}}.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:14px}}
.stage,.card{{background:var(--card);border:1px solid #dce3ea;border-radius:14px;padding:16px;box-shadow:0 6px 20px rgba(21,40,62,.06)}}.stage span{{display:block;margin-top:10px;font-weight:800;letter-spacing:.06em}}.stage.closed{{border-left:6px solid var(--closed)}}.stage.partial{{border-left:6px solid var(--partial)}}.stage.open{{border-left:6px solid var(--open)}}.stage.not_observed{{border-left:6px solid #7b8490}}
.badge{{display:inline-block;padding:3px 9px;border-radius:999px;background:#e9eef3;font-weight:700;font-size:12px}}table{{width:100%;border-collapse:collapse;background:white;border-radius:12px;overflow:hidden}}th,td{{padding:10px 12px;border-bottom:1px solid #e3e9ef;text-align:left;vertical-align:top}}th{{background:#eaf1f4}}code{{word-break:break-all}}footer{{max-width:1220px;margin:20px auto 60px;padding:0 28px;color:var(--muted)}}
</style></head><body>
<header><div>D-PMCS 1.0.0 · Bidirectional Proof Digestion Packet</div><h1>{html.escape(packet.title)}</h1><p>Non-aggregated proof metabolism record. No terminal truth/falsity verdict is produced.</p></header>
<main>
<h2>Status vector / 状态向量</h2><div class='grid'>{status_cells}</div>
<h2>Claim layers / 主张分层</h2><table><thead><tr><th>Layer</th><th>State</th><th>Claim</th></tr></thead><tbody>{claims}</tbody></table>
<h2>Friction map / 摩擦图</h2><div class='grid'>{frictions}</div>
<h2>Open bridges / 开放桥接</h2><table><thead><tr><th>ID</th><th>Source</th><th>Target</th><th>State</th><th>Obligation</th></tr></thead><tbody>{bridges}</tbody></table>
<h2>Reverse reconstruction contract / 逆向重构契约</h2><article class='card'><p><b>Core move:</b> {html.escape(data['reconstruction_contract']['core_move'])}</p><p><b>Reverse tasks:</b></p><ol>{''.join('<li>'+html.escape(x)+'</li>' for x in data['reconstruction_contract']['reverse_tasks'])}</ol><p><b>Success conditions:</b></p><ul>{''.join('<li>'+html.escape(x)+'</li>' for x in data['reconstruction_contract']['success_conditions'])}</ul></article>
<h2>Artifacts / 载体清单</h2><table><thead><tr><th>Path</th><th>Category</th><th>Bytes</th><th>SHA-256</th></tr></thead><tbody>{artifacts}</tbody></table>
<h2>Limitations / 边界</h2><ul>{limitations}</ul>
</main><footer>Generated at {html.escape(packet.generated_at)}. D-PMCS reports carrier, bridge, reconstruction, review and digestion states; it does not replace mathematical judgment.</footer>
</body></html>"""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(_ui_localize_html(doc), encoding="utf-8")


def render_inventory_dashboard(records: List[Dict[str, Any]], output_path: Path) -> None:
    rows = []
    for item in records:
        vector = item.get("status_vector", {})
        stage = " / ".join(f"{key[:4]}:{vector.get(key,'?')}" for key in STAGE_KEYS)
        flags = ", ".join(item.get("flags", []))
        rows.append(
            f"<tr><td><a href='{html.escape(item['url'])}'>{html.escape(item['name'])}</a></td><td>{html.escape(item.get('proof_family',''))}</td><td>{html.escape(item.get('risk_tier',''))}</td><td>{html.escape(flags)}</td><td><code>{html.escape(stage)}</code></td></tr>"
        )
    doc = f"""<!doctype html><html><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>D-PMCS Public Corpus Dashboard</title>
<style>body{{font:15px/1.5 Inter,system-ui,sans-serif;margin:0;background:#f3f6f9;color:#162334}}header{{padding:48px 6vw;background:linear-gradient(120deg,#11293e,#0b6f7a);color:white}}main{{padding:26px;max-width:1500px;margin:auto}}table{{width:100%;border-collapse:collapse;background:white}}th,td{{padding:10px;border:1px solid #dfe6ec;vertical-align:top}}th{{background:#e8f1f4;position:sticky;top:0}}code{{white-space:normal;font-size:12px}}a{{color:#086f7a}}</style></head>
<body><header><h1>D-PMCS Public Proof Corpus Dashboard</h1><p>README/root-level audit. No mathematical correctness verdict.</p></header><main><table><thead><tr><th>Repository</th><th>Family</th><th>Risk</th><th>Flags</th><th>Non-aggregated status vector</th></tr></thead><tbody>{''.join(rows)}</tbody></table></main></body></html>"""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(_ui_localize_html(doc), encoding="utf-8")


def write_inventory_csv(records: List[Dict[str, Any]], output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fields = ["repo_id", "name", "url", "proof_family", "risk_tier", "candidate_pilot", "flags"] + list(STAGE_KEYS)
    with output_path.open("w", encoding="utf-8-sig", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fields)
        writer.writeheader()
        for item in records:
            row = {key: item.get(key, "") for key in fields}
            row["flags"] = ";".join(item.get("flags", []))
            for key in STAGE_KEYS:
                row[key] = item.get("status_vector", {}).get(key, "")
            writer.writerow(row)


def write_hash_ledger(root: Path, output_path: Path) -> None:
    lines = []
    for path in sorted(root.rglob("*")):
        if path.is_file() and path != output_path:
            digest = hashlib.sha256(path.read_bytes()).hexdigest()
            lines.append(f"{digest}  {path.relative_to(root).as_posix()}")
    output_path.write_text(_ui_localize_html("\n".join(lines) + "\n"), encoding="utf-8")
