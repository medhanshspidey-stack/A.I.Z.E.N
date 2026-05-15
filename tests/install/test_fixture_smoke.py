"""Smoke test that the tmp_aizen_home fixture works."""

from __future__ import annotations

from pathlib import Path

from aizen.core import config as config_mod


def test_fixture_redirects_default_config_dir(tmp_aizen_home: Path) -> None:
    assert config_mod.DEFAULT_CONFIG_DIR == tmp_aizen_home
    assert tmp_aizen_home.exists()
    assert (tmp_aizen_home / ".state").exists()
    assert (tmp_aizen_home / ".state" / "models").exists()


def test_fixture_redirects_config_path(tmp_aizen_home: Path) -> None:
    assert config_mod.DEFAULT_CONFIG_PATH == tmp_aizen_home / "config.toml"
