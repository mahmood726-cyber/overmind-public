from __future__ import annotations

import os
import shutil
from pathlib import Path

import pytest

from overmind.config import AppConfig, default_data_dir, default_db_path

pytestmark = pytest.mark.skipif(os.name != "nt", reason="Windows path contract")


def test_default_paths_prefer_localappdata(monkeypatch):
    custom_localappdata = Path.home() / "codex_probe" / "overmind-public-localappdata"
    monkeypatch.delenv("OVERMIND_DATA_DIR", raising=False)
    monkeypatch.delenv("OVERMIND_DB_PATH", raising=False)
    monkeypatch.setenv("LOCALAPPDATA", str(custom_localappdata))

    expected_data_dir = custom_localappdata / "Overmind"
    assert default_data_dir() == expected_data_dir
    assert default_db_path() == expected_data_dir / "state" / "overmind.db"


def test_appconfig_uses_user_state_dir_by_default(monkeypatch):
    package_root = Path(__file__).resolve().parents[2]
    custom_localappdata = Path.home() / "codex_probe" / "overmind-public-config-defaults"
    shutil.rmtree(custom_localappdata, ignore_errors=True)
    monkeypatch.delenv("OVERMIND_DATA_DIR", raising=False)
    monkeypatch.delenv("OVERMIND_DB_PATH", raising=False)
    monkeypatch.setenv("LOCALAPPDATA", str(custom_localappdata))

    config = AppConfig.from_directory(config_dir=package_root / "config")
    expected_data_dir = custom_localappdata / "Overmind"
    try:
        assert config.data_dir == expected_data_dir
        assert config.db_path == expected_data_dir / "state" / "overmind.db"
        assert (expected_data_dir / "state").exists()
    finally:
        shutil.rmtree(custom_localappdata, ignore_errors=True)
