"""ET-088 diagnostic-only pytest plugin; records basetemp access-state transitions."""

from __future__ import annotations

import os

import pytest


_basetemp: str | None = None
_state: str | None = None


def _probe(phase: str, nodeid: str) -> None:
    global _state
    assert _basetemp is not None
    try:
        count = sum(1 for _ in os.scandir(_basetemp))
        state = f"ok entries={count}"
    except OSError as exc:
        state = f"{type(exc).__name__} errno={exc.errno} winerror={exc.winerror}: {exc}"
    if state != _state:
        print(f"ET088_BASETEMP_PROBE phase={phase} nodeid={nodeid} state={state}")
        _state = state


def pytest_sessionstart(session: pytest.Session) -> None:
    global _basetemp
    _basetemp = str(session.config._tmp_path_factory.getbasetemp())
    _probe("sessionstart", "<session>")


@pytest.hookimpl(wrapper=True, tryfirst=True)
def pytest_runtest_protocol(item: pytest.Item, nextitem: pytest.Item | None):
    _probe("before", item.nodeid)
    outcome = yield
    _probe("after", item.nodeid)
    return outcome


@pytest.hookimpl(tryfirst=True)
def pytest_sessionfinish(session: pytest.Session, exitstatus: int) -> None:
    _probe("sessionfinish", "<session>")
