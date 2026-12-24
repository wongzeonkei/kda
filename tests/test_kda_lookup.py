# SPDX-License-Identifier: Apache-2.0
from pathlib import Path

import pytest

from scripts import kda_lookup as kda


def test_all_published_routes_resolve():
    for topic in kda.routes(kda.index_path(kda.ROOT, None)):
        assert kda.lookup(kda.ROOT, topic=topic, read=True).startswith("# ")


def test_only_selected_guide_is_read(monkeypatch):
    reads = []
    original = Path.read_text

    def record(path, **kwargs):
        reads.append(path.name)
        return original(path, **kwargs)

    monkeypatch.setattr(Path, "read_text", record)
    assert "autotune" in kda.lookup(kda.ROOT)
    assert kda.lookup(kda.ROOT, topic="autotune") == "docs/optimization/autotune.md"
    assert reads == ["INDEX.md", "INDEX.md"]
    reads.clear()
    kda.lookup(kda.ROOT, topic="autotune", read=True)
    assert reads == ["INDEX.md", "autotune.md"]


def test_backend_uses_only_its_own_table(tmp_path):
    index = kda.index_path(tmp_path, "example")
    index.parent.mkdir(parents=True)
    index.write_text("| sync | Wait | [Details](wait.md) |\n", encoding="utf-8")
    with pytest.raises(ValueError, match="Missing"):
        kda.lookup(tmp_path, "example", "sync")
    (index.parent / "wait.md").write_text("local evidence", encoding="utf-8")
    assert kda.lookup(tmp_path, "example", "sync", True) == "local evidence"


@pytest.mark.parametrize("kwargs", [
    {"topic": "no-such-topic"}, {"backend": "../docs"}, {"read": True},
    {"backend": "no-such-backend"},
])
def test_invalid_requests_fail_explicitly(kwargs):
    with pytest.raises(ValueError):
        kda.lookup(kda.ROOT, **kwargs)


@pytest.mark.parametrize("rows", [
    "| sync | Wait | [Details](../outside.md) |",
    "| sync | Wait | [A](a.md) |\n| sync | Wait | [B](b.md) |",
    "| sync | Wait | [A](https://example.org/a.md) |",
])
def test_reject_ambiguous_or_external_routes(tmp_path, rows):
    index = tmp_path / "INDEX.md"
    index.write_text(rows, encoding="utf-8")
    with pytest.raises(ValueError):
        kda.routes(index)
