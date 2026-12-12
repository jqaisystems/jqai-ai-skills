"""Keep release checks strict. Opt in locally only on restricted Windows hosts."""
import os
import shutil
import stat
import subprocess
import unittest


def restricted_local():
    return (os.name == "nt" and os.environ.get("JQAI_RESTRICTED_TESTS") == "1"
            and "CI" not in os.environ and "GITHUB_ACTIONS" not in os.environ)


def create_junction(link, target):
    # Both paths point inside a disposable test directory. Send paths as data.
    setup = """
    try {
        New-Item -ItemType Junction -Path $env:JQ_LINK -Target $env:JQ_TARGET -ErrorAction Stop | Out-Null
    } catch [System.ComponentModel.Win32Exception] {
        if ($_.Exception.NativeErrorCode -eq 5) { exit 95 }
        throw
    }
    """
    result = subprocess.run(
        [shutil.which("pwsh") or "powershell.exe", "-NoProfile", "-Command", setup],
        env={**os.environ, "JQ_LINK": str(link), "JQ_TARGET": str(target)},
        capture_output=True, timeout=20)
    if result.returncode == 95 and restricted_local():
        raise unittest.SkipTest("Windows denied junction creation (error 5). Native check pending.")
    result.check_returncode()
    if not (link.lstat().st_file_attributes & stat.FILE_ATTRIBUTE_REPARSE_POINT):
        raise AssertionError("Fixture is not a reparse point")


def check_bash_startup(exe):
    if not restricted_local():
        return
    probe = subprocess.run([exe, "--version"], capture_output=True, timeout=15)
    if (probe.returncode == 0xC0000142 and b"NtCreateDirectoryObject" in probe.stderr
            and b"0xC0000022" in probe.stderr):
        raise unittest.SkipTest("Windows denied Git Bash startup. Bash installer check pending.")
    probe.check_returncode()
