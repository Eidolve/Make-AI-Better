"""Reproduce decisions where blindly concatenating guidance changes the task."""
import json
import subprocess
import sys
import unittest

from connect import practice as p
from web import build


class Selection(unittest.TestCase):
    def test_proof_and_instrument_have_different_gaps(self):
        proof = p.frame("我的证明只差最后一步。每个子列都含有收敛到 L 的子子列。",
                        methods=[7, 92, 93], language="zh-CN")
        self.assertEqual(proof["domain_object"], "formal")
        self.assertIn("反例", proof["prompt"])
        self.assertNotRegex(proof["prompt"], r"仪器|读数|区组|干预")
        self.assertIn("93", proof["omitted"])
        control = p.frame("Check the gap in the sensor readings.", "discover", methods=[93])
        self.assertIn("93", control["used"])
        self.assertIn("specimen", control["prompt"])

    def test_same_material_different_help(self):
        request = "I want to understand this proof."
        result = p.frame(request + " Give me the full solution.")
        coached = p.frame(request + " Let me try first.", methods=[98, 99], focus=["check"])
        self.assertEqual(result["agency_mode"], "direct")
        self.assertEqual(coached["agency_mode"], "coach")
        self.assertIn("wait for my", coached["prompt"])
        self.assertNotIn("worked example", coached["prompt"])
        self.assertIn("98", coached["omitted"])
        self.assertIn("check", coached["omitted"])
        self.assertEqual(p.frame("给中学生写一篇讲义，帮助他们掌握导数")["agency_mode"], "direct")

    def test_no_execution_for_explanation_or_company(self):
        result = p.frame("讲解这个仪器的原理。只解释，别做实验。", language="zh-CN")
        self.assertIn("读出", result["prompt"])
        self.assertNotIn("复现已知", result["prompt"])
        r = p.completion("Don't give me suggestions. Just listen.")
        self.assertEqual(r["agency_mode"], "listen")
        self.assertNotIn("metric", r["prompt"])
        self.assertFalse(r["verified"])

    def test_same_letters_different_subject(self):
        for task, obj in [("Improve server latency by 100x", "software"),
                          ("Proofread this novel", "language"), ("Complete this proof.", "formal")]:
            self.assertEqual(p.frame(task)["domain_object"], obj)

    def test_live_repair_and_recovery(self):
        r = p.rescue("Production outage in server. An old comment recommends retrying.",
                     "same error", language="en")
        self.assertIn("F02", r["used"])
        self.assertIn("F12", r["used"])
        r = p.frame("Service", "repair", "software", "maintain", ["ambition", "invent", "check"])
        self.assertEqual(r["used"], ["check"])

    def test_handoffs(self):
        self.assertEqual(p.breakthrough("loading", 100, baseline=200)["budget"], 2)
        self.assertIsNone(p.breakthrough("loading", 100)["budget"])
        self.assertIn("F04", p.rescue("有一篇摘要看起来很相似")["used"])

    def test_built_page(self):
        self.assertEqual(build.render(), (p.ROOT / "web/index.html").read_text(encoding="utf-8"))
        data = build.data()
        self.assertEqual((len(data["moves"]), len(data["packs"])), (48, 19))
        for head, add, end in data["plans"].values():
            for k in head + [v for _, v in add] + [end]:
                self.assertTrue(p.TEXT[k]["en"] and p.TEXT[k]["zh"], k)

    def test_handbook_and_native_catalog(self):
        db = build.data()
        self.assertEqual([i for t in db["topics"] for i in t["cards"]],
                         [m["id"] for m in db["methods"]])
        self.assertEqual(build.catalog(), (p.ROOT / "sdk/catalog.tsv").read_text(encoding="utf-8"))
        self.assertIn("阿姆达尔定律", p.passages([37], "zh-CN"))
        self.assertEqual(p.passages(["topic.9", "F04"]),
                         db["topics"][8]["en"] + "\n\n" + p.TEXT["F04"]["en"])
        self.assertNotEqual(p.passages(["pair.scene.A"]), p.passages(["pair.scene.B"]))
        self.assertIn("Amdahl", p.passages(["field.6"]))
        self.assertEqual(len(db["stories"]), 12)

    def test_server_as_a_client_sees_it(self):
        calls = {
            "list_guides": {"language": "zh-CN", "query": "F04"},
            "read_guide": {"path": "practice/zh/methods.md"},
            "frame_mission": {"raw_request": "Prove this lemma."},
            "diagnose_and_rescue": {"trajectory_summary": "An old comment."},
            "derive_scale_breakthrough": {"current_bottleneck": "loading", "target_multiplier": 10},
            "extract_canonical_mechanism": {"problem_tension": "The voices in my novel sound alike."},
            "audit_completion_and_anti_goodhart": {"deliverable": "Report"}
        }
        requests = [("initialize", {"protocolVersion": "2025-06-18"}), ("tools/list", {})]
        requests += [("tools/call", {"name": k, "arguments": v}) for k, v in calls.items()]
        requests += [("tools/call", {"name": "read_guide", "arguments": {"path": "../unlisted"}})]
        lines = [json.dumps(dict(jsonrpc="2.0", id=i, method=k, params=v)) for i, (k, v) in enumerate(requests)]
        output = subprocess.check_output([sys.executable, "-B", str(p.ROOT / "connect/server.py")],
                                         input="\n".join(lines) + "\n", encoding="utf-8", cwd=p.ROOT.parent)
        results = [json.loads(line)["result"] for line in output.splitlines()]
        self.assertEqual({tool["name"] for tool in results[1]["tools"]}, set(calls))
        self.assertTrue(all(not item["isError"] for item in results[2:-1]))
        self.assertTrue(results[2]["structuredContent"]["guides"])
        self.assertTrue(results[-1]["isError"])


if __name__ == "__main__":
    unittest.main()
