"""Run the test suite with temporary data and system actions blocked."""
import ctypes
import os
import socket
import subprocess
import sys
import tempfile
import unittest
import winreg
from pathlib import Path
from unittest.mock import patch


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    with tempfile.TemporaryDirectory(prefix="netrepair-offline-") as runtime:
        for variable in ("ProgramData", "ALLUSERSPROFILE", "APPDATA", "LOCALAPPDATA"):
            os.environ[variable] = runtime
        os.environ["QT_QPA_PLATFORM"] = "offscreen"
        sys.path.insert(0, str(root))

        from PySide6.QtCore import QSettings

        QSettings.setDefaultFormat(QSettings.IniFormat)
        for scope in (QSettings.UserScope, QSettings.SystemScope):
            QSettings.setPath(QSettings.IniFormat, scope, runtime)

        blockers = []
        targets = (
            "subprocess.run", "subprocess.Popen", "os.system", "os.startfile",
            "socket.create_connection", "socket.socket.connect", "socket.socket.connect_ex",
            "winreg.SetValueEx", "winreg.DeleteValue", "winreg.CreateKey",
            "ctypes.windll.shell32.ShellExecuteW",
        )
        try:
            for target in targets:
                blocker = patch(target, side_effect=AssertionError(f"Offline tests block {target}"))
                blocker.start()
                blockers.append(blocker)

            suite = unittest.defaultTestLoader.discover(str(root / "tests"))
            result = unittest.TextTestRunner(verbosity=2).run(suite)
            return 0 if result.wasSuccessful() else 1
        finally:
            for blocker in reversed(blockers):
                blocker.stop()


if __name__ == "__main__":
    sys.exit(main())
