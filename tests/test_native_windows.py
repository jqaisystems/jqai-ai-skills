"""Prove the narrow local exception cannot turn a failed install into a pass."""
import os
from pathlib import Path
import subprocess
import unittest
from unittest.mock import patch

import native_windows as native


class PlatformTests(unittest.TestCase):
    def test_strict_by_default_and_in_ci(self):
        for env in ({}, {"JQAI_RESTRICTED_TESTS": "0"},
                    {"JQAI_RESTRICTED_TESTS": "1", "CI": "true"},
                    {"JQAI_RESTRICTED_TESTS": "1", "GITHUB_ACTIONS": "true"}):
            with self.subTest(env=env), patch.dict(os.environ, env, clear=True):
                self.assertFalse(native.restricted_local())

    def test_opt_in_is_windows_only(self):
        with patch.dict(os.environ, {"JQAI_RESTRICTED_TESTS": "1"}, clear=True):
            self.assertEqual(native.restricted_local(), os.name == "nt")

    def test_junction_errors(self):
        for allow, code, error in [(False, 95, subprocess.CalledProcessError),
                                   (True, 95, unittest.SkipTest),
                                   (True, 1, subprocess.CalledProcessError)]:
            with self.subTest(allow=allow, code=code), patch.object(
                    native, "restricted_local", return_value=allow), patch.object(
                    subprocess, "run", return_value=subprocess.CompletedProcess([], code)):
                with self.assertRaises(error):
                    native.create_junction(Path("fixture"), Path("destination"))

    def test_bash_diagnostics(self):
        denied = b"NtCreateDirectoryObject 0xC0000022"
        for code, message, error in [(0xC0000142, denied, unittest.SkipTest),
                                     (1, denied, subprocess.CalledProcessError),
                                     (0xC0000142, b"other", subprocess.CalledProcessError)]:
            with self.subTest(code=code, message=message), patch.object(
                    native, "restricted_local", return_value=True), patch.object(
                    subprocess, "run", return_value=subprocess.CompletedProcess([], code, stderr=message)):
                with self.assertRaises(error):
                    native.check_bash_startup("synthetic")

    def test_no_bash_probe_in_strict_mode(self):
        with patch.object(native, "restricted_local", return_value=False), patch.object(
                subprocess, "run") as probe:
            native.check_bash_startup("synthetic")
            probe.assert_not_called()
