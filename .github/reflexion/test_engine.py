import json
import subprocess
import sys
import unittest
from pathlib import Path
from engine import MAX_STDIN_BYTES, retrieve, validate

def lesson(id="a", **kw):
    return dict(dict(id=id, tags=["docker"], trigger="build failure",
        evidence="a"*40, action="inspect build logs", status="approved",
        supersedes=None), **kw)

class EngineTests(unittest.TestCase):
    def test_relevance(self):
        a = lesson()
        self.assertEqual(retrieve([a], "docker"), [a])
        self.assertEqual(retrieve([a], "unrelated"), [])
    def test_budget(self):
        self.assertEqual(retrieve([lesson()], "docker", budget=2), [])
        self.assertEqual(retrieve([lesson()], "docker", limit=0), [])
    def test_invalid_budget(self):
        for budget in (-1, 0, 1):
            with self.assertRaises(ValueError):
                retrieve([], "docker", budget=budget)
        with self.assertRaises(ValueError):
            retrieve([], "docker", limit=-1)
    def test_credential_screen(self):
        for action in ("token=" + "x"*24, "-----BEGIN PRIVATE KEY-----", "ghp_" + "x"*30):
            with self.assertRaisesRegex(ValueError, "Potential credential"):
                validate([lesson(action=action)])
    def test_candidate(self):
        self.assertEqual(retrieve([lesson(status="candidate")], "docker"), [])
    def test_supersession(self):
        a = lesson()
        b = lesson("b", action="inspect failed build step", supersedes="a")
        self.assertEqual(retrieve([a,b], "docker"), [b])
    def test_duplicate(self):
        with self.assertRaises(ValueError):
            validate([lesson(), lesson("b", action="Inspect build logs!")])
    def test_malformed(self):
        with self.assertRaises(ValueError):
            validate([{}])
    def test_order(self):
        a = lesson()
        b = lesson("b", action="verify build output")
        self.assertEqual(retrieve([b,a], "docker"), [a,b])

    def test_cli_input(self):
        script = Path(__file__).with_name("engine.py")
        store = script.with_name("lessons.json")
        original = store.read_bytes()
        cases = [
            (["validate", "--stdin"], json.dumps([lesson(action="inspect café logs")], ensure_ascii=False).encode(), 0, b"OK\n"),
            (["validate", "--stdin"], b"[{}]", 1, b"Invalid lesson fields\n"),
            (["validate", "--stdin"], b"{}", 1, b"Expected a list\n"),
            (["validate", "--stdin"], b"", 1, b"Expected UTF-8 lesson JSON on stdin\n"),
            (["validate", "--stdin"], b"\xff", 1, b"Expected UTF-8 lesson JSON on stdin\n"),
            (["validate", "--stdin"], b'{"synthetic-marker":', 1, b"Expected UTF-8 lesson JSON on stdin\n"),
            (["validate", "--stdin"], b"[" * 2048, 1, b"Expected UTF-8 lesson JSON on stdin\n"),
            (["validate", "--stdin"], b" " * (MAX_STDIN_BYTES + 1), 1, b"Lesson input exceeds 1 MiB\n"),
            (["validate", "--stdin"], b"[]" + b" " * (MAX_STDIN_BYTES - 2), 0, b"OK\n"),
            (["validate"], b"ignored input", 0, b"OK\n"),
            (["retrieve", "unrelated"], b"ignored input", 0,
             (json.dumps(retrieve(json.loads(original), "unrelated"), ensure_ascii=True) + "\n").encode()),
        ]
        for args, payload, code, output in cases:
            with self.subTest(args=args, payload=payload[:20]):
                result = subprocess.run([sys.executable, str(script), *args], input=payload,
                                        capture_output=True, timeout=5)
                self.assertEqual(result.returncode, code)
                self.assertEqual(result.stdout, output if code == 0 else b"")
                self.assertEqual(result.stderr, output if code != 0 else b"")
                self.assertEqual(store.read_bytes(), original)

    def test_stdin_requires_validation(self):
        script = Path(__file__).with_name("engine.py")
        for args in (["retrieve", "--stdin"], ["validate", "query", "--stdin"], ["validate", "", "--stdin"]):
            with self.subTest(args=args):
                result = subprocess.run([sys.executable, str(script), *args], input=b"[]",
                                        capture_output=True, timeout=5)
                self.assertEqual(result.returncode, 2)
                self.assertEqual(result.stdout, b"")
                self.assertIn(b"--stdin requires validate without a query", result.stderr)

if __name__ == "__main__":
    unittest.main()
