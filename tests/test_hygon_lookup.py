# SPDX-License-Identifier: Apache-2.0
from pathlib import Path

import pytest

from scripts import kda_lookup as kda


def test_hygon_routes_are_local_and_common_topics_stay_independent():
    index = kda.index_path(kda.ROOT, "hygon")
    for topic in kda.routes(index):
        assert kda.lookup(kda.ROOT, "hygon", topic, True).startswith("# ")
    assert "chunk-gla" not in kda.lookup(kda.ROOT)
    assert kda.lookup(kda.ROOT, topic="fusion").startswith("docs/optimization/")


@pytest.mark.parametrize(("topic", "filename"), [
    ("resources", "troubleshooting.md"),
    ("autotune", "autotune.md"),
    ("fusion", "cases/chunk-gla.md"),
    ("sync", "cases/infllmv2-attention.md"),
    ("causal-tail", "cases/parallel-parallax.md"),
])
def test_backend_reads_only_the_requested_evidence(monkeypatch, topic, filename):
    opened = []
    read_text = Path.read_text
    refs = kda.index_path(kda.ROOT, "hygon").parent

    def record(path, **kwargs):
        opened.append(path.relative_to(refs).as_posix())
        return read_text(path, **kwargs)

    monkeypatch.setattr(Path, "read_text", record)
    kda.lookup(kda.ROOT, "hygon", topic, True)
    assert opened == ["INDEX.md", filename]
