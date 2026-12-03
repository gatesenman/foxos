"""Guards for secrets, workspace roots, lock keys, and host-place detection."""

from __future__ import annotations

import json
import os
import tempfile
import unittest
from pathlib import Path

from foxos.errors import FoxError
from foxos.hostguard import place
from foxos.locks import _lock_file
from foxos.secrets import _check_name, _load, get, put
from foxos.workspace import Workspace, default_root


class TestSecretNames(unittest.TestCase):
    def test_whitespace_only_names_are_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            os.environ["FOXOS_HOME"] = td
            with self.assertRaises(FoxError) as ctx:
                put("   \t  ", "s3cret-value")
            self.assertEqual(ctx.exception.code, "USAGE")


class TestSecretBom(unittest.TestCase):
    def test_utf8_bom_secrets_file_is_readable(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            os.environ["FOXOS_HOME"] = td
            path = Path(td) / "secrets.json"
            payload = {"OPENAI_API_KEY": {"value": "sk-live-abcdef", "updated": "2026-01-01T00:00:00+0000"}}
            path.write_bytes(b"\xef\xbb\xbf" + json.dumps(payload).encode("utf-8"))
            loaded = _load()
            self.assertIn("OPENAI_API_KEY", loaded)
            self.assertEqual(get("OPENAI_API_KEY"), "sk-live-abcdef")


class TestWorkspaceRoot(unittest.TestCase):
    def test_foxos_workspace_strips_and_expands_user(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            home = Path(td) / "home"
            home.mkdir()
            target = home / "ws"
            target.mkdir()
            old_home = os.environ.get("HOME")
            os.environ["HOME"] = str(home)
            os.environ["FOXOS_WORKSPACE"] = "  ~/ws  "
            try:
                root = default_root()
                self.assertEqual(root.resolve(), target.resolve())
            finally:
                if old_home is None:
                    os.environ.pop("HOME", None)
                else:
                    os.environ["HOME"] = old_home
                os.environ.pop("FOXOS_WORKSPACE", None)


class TestLockNormalization(unittest.TestCase):
    def test_equivalent_relative_paths_share_a_lock_file(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            ws = Workspace(td)
            a = _lock_file(ws, "docs/a.txt")
            b = _lock_file(ws, "docs/foo/../a.txt")
            c = _lock_file(ws, "docs//a.txt")
            self.assertEqual(a, b)
            self.assertEqual(a, c)


if __name__ == "__main__":
    unittest.main()
