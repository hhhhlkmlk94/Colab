"""Tests for Premium entitlement UI (ad-free build)."""

from __future__ import annotations

import sys
import types
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))


class _FakePage:
    def __init__(self, mobile: bool = False):
        import flet as ft

        self.platform = ft.PagePlatform.ANDROID if mobile else ft.PagePlatform.WINDOWS
        self.web = False
        self.services = []
        self.tasks = []

    def run_task(self, fn, *args):
        import asyncio

        result = fn(*args)
        if asyncio.iscoroutine(result):
            asyncio.run(result)

    def update(self):
        pass


def test_settings_ai_section_reports_the_premium_cap():
    """The credits row must show 500 for premium, 50 for free."""
    from screens.settings import ai_section

    page = _FakePage(mobile=False)
    credits = types.SimpleNamespace()
    state_ = types.SimpleNamespace(
        ai_model="auto",
        ai_router_url="x",
        is_premium=True,
    )

    async def _balance():
        return 500 if state_.is_premium else 50

    def _cap():
        return 500 if state_.is_premium else 50

    credits.get_balance = _balance
    credits.daily_cap = _cap
    services = types.SimpleNamespace(
        credits=credits,
        storage=None,
        premium=types.SimpleNamespace(available=True),
    )
    ai_section.build_ai_section(page, state_, services)  # schedules the load
    column = ai_section.build_ai_section(page, state_, services)  # rebuild
    texts = _flatten(column)
    assert any("500" in t for t in texts), texts


def _flatten(control, out=None) -> list[str]:
    if out is None:
        out = []
    for child in getattr(control, "controls", []) or []:
        _flatten(child, out)
    value = getattr(control, "value", None)
    if isinstance(value, str) and value:
        out.append(value)
    for attr in ("title", "subtitle", "content", "trailing"):
        inner = getattr(control, attr, None)
        if inner is not None and inner is not control:
            _flatten(inner, out)
    return out
