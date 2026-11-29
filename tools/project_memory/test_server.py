"""Offline unit tests for the isolated memory spike."""
import importlib.util
from concurrent.futures import ThreadPoolExecutor
import os
from pathlib import Path
import tempfile
from threading import Barrier
import unittest

SPEC = importlib.util.spec_from_file_location("project_memory", Path(__file__).with_name("server.py"))
memory = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(memory)


class MemoryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        os.environ["PROJECT_MEMORY_DIR"] = self.temp.name

    def tearDown(self):
        os.environ.pop("PROJECT_MEMORY_DIR", None)
        self.temp.cleanup()

    def test_persistence_recall_dedup_and_invalidation(self):
        source = "https://github.com/BMWfan/mediarr-card/issues/39"
        first = memory.add("Plex fullscreen overlay uses a shared renderer", source)
        again = memory.add("Plex fullscreen overlay uses a shared renderer", source)
        self.assertEqual(first["id"], again["id"])
        self.assertEqual(len(memory.recall("Plex overlay")["memories"]), 1)
        self.assertTrue(memory.invalidate(first["id"])["invalidated"])
        self.assertEqual(memory.recall("Plex overlay")["memories"], [])

    def test_concurrent_first_writes_and_retries(self):
        writers = 8
        start = Barrier(writers)

        def record():
            start.wait(timeout=10)
            return memory.add("synthetic concurrent fixture", "local-test:concurrent")["id"]

        with ThreadPoolExecutor(max_workers=writers) as pool:
            futures = [pool.submit(record) for _ in range(writers)]
            ids = {future.result() for future in futures}
            self.assertEqual(len(ids), 1)
            self.assertEqual(len(memory.recall("concurrent")["memories"]), 1)
            self.assertTrue(memory.invalidate(ids.pop())["invalidated"])
            retries = [pool.submit(record) for _ in range(writers)]
            for retry in retries:
                retry.result()
        self.assertEqual(memory.recall("concurrent")["memories"], [])

    def test_repository_source_boundary_and_secrets(self):
        with self.assertRaises(ValueError):
            memory.add("other repo", "https://github.com/BMWfan/paperless-ai/issues/1")
        with self.assertRaises(ValueError):
            memory.add("api_key=dummy", "local-test:fixture")

    def test_recall_budget_can_skip_a_large_match(self):
        memory.add("cinema poster " + "long " * 100, "local-test:fixture")
        small = memory.add("cinema", "local-test:fixture")
        result = memory.recall("cinema poster", budget=30)
        self.assertEqual([row["id"] for row in result["memories"]], [small["id"]])
        self.assertLessEqual(result["estimated_tokens"], 30)
        self.assertEqual(memory.recall("cinema", budget=0)["memories"], [])
        for invalid in (-1, True, memory.TOKEN_LIMIT + 1):
            with self.assertRaises(ValueError):
                memory.recall("cinema", budget=invalid)

    def test_mcp_handshake(self):
        self.assertEqual(memory.handle({"method": "initialize"})["serverInfo"]["name"], memory.SERVER)
        self.assertEqual(len(memory.handle({"method": "tools/list"})["tools"]), 3)


if __name__ == "__main__":
    unittest.main()
