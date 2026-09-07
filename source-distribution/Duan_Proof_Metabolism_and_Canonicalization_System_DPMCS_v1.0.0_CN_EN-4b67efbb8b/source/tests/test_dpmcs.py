from __future__ import annotations

import json
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from dpmcs.analyzer import analyze_target
from dpmcs.renderer import render_packet_html, write_packet
from dpmcs.scanner import classify_path, safe_explode_zip, scan_target
from dpmcs.verifier import verify_file, verify_packet


class DPMCSTest(unittest.TestCase):
    def test_classify_formal(self):
        self.assertEqual(classify_path("proof/Main.lean"), "formal-proof")

    def test_scan_directory(self):
        records, warnings = scan_target(ROOT / "examples" / "pilot_twin_prime_carrier")
        self.assertGreaterEqual(len(records), 5)
        self.assertEqual(warnings, [])

    def test_analyze_no_terminal_verdict(self):
        packet = analyze_target(ROOT / "examples" / "pilot_twin_prime_carrier")
        raw = packet.to_dict()
        self.assertNotIn("verdict", raw)
        self.assertIn("canonicalization", raw["status_vector"])

    def test_write_and_verify(self):
        with tempfile.TemporaryDirectory() as tmp:
            packet = analyze_target(ROOT / "examples" / "pilot_twin_prime_carrier")
            path = write_packet(packet, Path(tmp))
            ok, errors = verify_file(path)
            self.assertTrue(ok, errors)

    def test_reject_verdict_field(self):
        packet = analyze_target(ROOT / "examples" / "pilot_twin_prime_carrier").to_dict()
        packet["verdict"] = "TRUE"
        ok, errors = verify_packet(packet)
        self.assertFalse(ok)
        self.assertTrue(any("verdict" in item for item in errors))

    def test_render_html(self):
        with tempfile.TemporaryDirectory() as tmp:
            packet = analyze_target(ROOT / "examples" / "pilot_twin_prime_carrier")
            path = Path(tmp) / "packet.html"
            render_packet_html(packet, path)
            self.assertIn("Status vector", path.read_text(encoding="utf-8"))

    def test_safe_explode(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            archive = tmp_path / "sample.zip"
            with zipfile.ZipFile(archive, "w") as zf:
                zf.writestr("good/file.txt", "ok")
                zf.writestr("../escape.txt", "bad")
            out = tmp_path / "out"
            files = safe_explode_zip(archive, out)
            self.assertEqual(files, ["good/file.txt"])
            self.assertFalse((tmp_path / "escape.txt").exists())

    def test_inventory_has_recommended_pilot(self):
        inventory = json.loads((ROOT / "examples" / "duan_public_inventory.json").read_text(encoding="utf-8"))
        pilots = [item for item in inventory["records"] if item.get("candidate_pilot")]
        self.assertEqual(len(pilots), 1)
        self.assertEqual(pilots[0]["repo_id"], "twin-prime-tbcohc")


if __name__ == "__main__":
    unittest.main()
