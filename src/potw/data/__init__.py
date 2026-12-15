"""Locate and load the bundled problem bank and recorded answers."""

from __future__ import annotations

import json
import os
from importlib import resources
from pathlib import Path
from typing import Any


def find_data_dir() -> Path:
    """Return the directory containing ``problems.json`` and ``answers.json``.

    By default this is the package data directory ``potw/data/`` loaded via
    :mod:`importlib.resources`, so it works from any working directory after a
    regular install. Set ``POTW_DATA_DIR`` to override it with a custom directory.
    """

    override = os.environ.get("POTW_DATA_DIR")
    if override:
        candidate = Path(override)
        if not (candidate / "problems.json").is_file():
            raise FileNotFoundError(
                f"Could not find problems.json in POTW_DATA_DIR={override!r}."
            )
        return candidate

    resource_dir = resources.files("potw.data")
    if not resource_dir.joinpath("problems.json").is_file():
        raise FileNotFoundError(
            "Could not find bundled data/problems.json. Reinstall the package "
            "or set POTW_DATA_DIR."
        )
    return Path(str(resource_dir))


def load_problems() -> list[dict[str, Any]]:
    with (find_data_dir() / "problems.json").open(encoding="utf-8") as fh:
        return json.load(fh)


def load_answers() -> list[dict[str, Any]]:
    with (find_data_dir() / "answers.json").open(encoding="utf-8") as fh:
        return json.load(fh)


def answers_by_id() -> dict[int, dict[str, Any]]:
    return {entry["id"]: entry for entry in load_answers()}
