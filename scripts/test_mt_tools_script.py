#!/usr/bin/env python3
"""
Lightweight sanity-test script for the mt_tools package.

This script performs quick checks that the package can be imported,
that core example functionality and utility helpers behave as expected,
and that the CLI prints the current welcome message.

Exit code: 0 = success, 1 = failure.
"""
import sys
import subprocess
import traceback

ROOT = __file__

def fail(msg):
    print("FAIL:", msg)
    sys.exit(1)

def main():
    print("Running mt_tools sanity checks...")

    # 1) Import package
    try:
        import mt_tools
    except Exception as exc:
        fail(f"Unable to import package 'mt_tools': {exc}\n" + traceback.format_exc())
    print("- Imported package 'mt_tools'")

    # 2) Core API checks
    try:
        from mt_tools import core
    except Exception as exc:
        fail(f"Unable to import mt_tools.core: {exc}\n" + traceback.format_exc())

    if not hasattr(core, 'example_function'):
        fail("mt_tools.core.example_function is missing")
    # example_function is a placeholder that returns None; accept that
    try:
        _ = core.example_function()
    except Exception as exc:
        fail(f"Calling example_function raised: {exc}\n" + traceback.format_exc())
    print("- mt_tools.core.example_function callable")

    if not hasattr(core, 'ExampleClass'):
        fail("mt_tools.core.ExampleClass is missing")
    try:
        inst = core.ExampleClass()
        out = inst.example_method()
    except Exception as exc:
        fail(f"Instantiating/using ExampleClass raised: {exc}\n" + traceback.format_exc())
    expected = "Example attribute"
    if out != expected:
        fail(f"ExampleClass.example_method returned {out!r}, expected {expected!r}")
    print("- mt_tools.core.ExampleClass.example_method returned expected value")

    # 3) Utility helpers
    try:
        from mt_tools.utils import helpers
    except Exception as exc:
        fail(f"Unable to import mt_tools.utils.helpers: {exc}\n" + traceback.format_exc())

    if helpers.some_utility_function(2, 3) != 5:
        fail("helpers.some_utility_function did not return expected result for (2,3)")
    print("- mt_tools.utils.helpers.some_utility_function works for simple inputs")

    # 4) CLI output (run in subprocess to avoid messing with current argv)
    try:
        cmd = [sys.executable, "-c", "from mt_tools import cli; cli.main()"]
        proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, timeout=10)
    except Exception as exc:
        fail(f"Running CLI subprocess failed: {exc}\n" + traceback.format_exc())

    combined = (proc.stdout or "") + (proc.stderr or "")
    if "Welcome to mt_tools CLI!" not in combined:
        print("--- CLI stdout ---")
        print(proc.stdout)
        print("--- CLI stderr ---")
        print(proc.stderr)
        fail("CLI output did not contain expected welcome message")
    print("- CLI printed welcome message as expected")

    print("All sanity checks passed.")
    return 0

if __name__ == '__main__':
    try:
        sys.exit(main())
    except SystemExit:
        raise
    except Exception:
        print(traceback.format_exc())
        sys.exit(1)
