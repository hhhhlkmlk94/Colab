"""AI credit pill + wallet dialog."""

from __future__ import annotations

import flet as ft

from core import tokens
from core.channel import CHANNEL
from core.constants import (
    COST_STEP,
    DAILY_FREE_CREDITS,
    DAILY_PREMIUM_CREDITS,
)
from core.theme import AppColors
from services.ai_credits import credit_word


def _credit_color(credits: int) -> str:
    if credits > 20:
        return AppColors.SUCCESS
    if credits >= 5:
        return AppColors.WARNING
    return AppColors.ERROR


def _row(
    icon: ft.IconData,
    title: str,
    subtitle: str,
    trailing: ft.Control,
) -> ft.Container:
    """Wallet row; the shape lives in DDGS's core.ui.setting_row."""
    icon_box = ft.Container(
        content=ft.Icon(
            icon,
            size=tokens.ICON_MD,
            color=ft.Colors.ON_SURFACE_VARIANT,
        ),
        width=tokens.ICON_BOX if hasattr(tokens, "ICON_BOX") else 36,
        height=tokens.ICON_BOX if hasattr(tokens, "ICON_BOX") else 36,
        border_radius=tokens.ICON_BOX_RADIUS if hasattr(tokens, "ICON_BOX_RADIUS") else 8,
        bgcolor=ft.Colors.with_opacity(0.08, ft.Colors.ON_SURFACE),
        alignment=ft.Alignment.CENTER,
    )
    return ft.Container(
        content=ft.Row(
            [
                icon_box,
                ft.Column(
                    [
                        ft.Text(
                            title, size=tokens.FONT_SM, weight=ft.FontWeight.W_600
                        ),
                        ft.Text(
                            subtitle,
                            size=tokens.FONT_XS,
                            color=ft.Colors.ON_SURFACE_VARIANT,
                            max_lines=3,
                        ),
                    ],
                    spacing=1,
                    tight=True,
                    expand=True,
                ),
                trailing,
            ],
            spacing=10,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        padding=ft.Padding(0, 4, 0, 4),
    )


def _cost_row(label: str, cost: str) -> ft.Container:
    if cost == "free":
        return _row(
            ft.Icons.MONEY_OFF_ROUNDED,
            label,
            "不消耗额度",
            ft.Text(
                "免费",
                size=tokens.FONT_SM,
                weight=ft.FontWeight.W_600,
                color=AppColors.SUCCESS,
            ),
        )
    return _row(
        ft.Icons.BOLT_ROUNDED,
        label,
        "每次回复与工具调用",
        ft.Text(
            str(cost),
            size=tokens.FONT_SM,
            weight=ft.FontWeight.W_600,
            color=ft.Colors.PRIMARY,
        ),
    )


def show_wallet_dialog(page: ft.Page, state, services) -> None:
    """Balance, cost table and the premium link."""
    is_premium = bool(getattr(state, "is_premium", False))

    balance_text = ft.Text(
        str(getattr(state, "credits_remaining", 0)),
        size=tokens.FONT_XL,
        weight=ft.FontWeight.BOLD,
        color=_credit_color(getattr(state, "credits_remaining", 0)),
    )

    def _open_premium(e=None):
        _close()
        state.current_tab = 4
        try:
            page.route = "/settings"
        except Exception:
            pass
        page.update()

    def _close(e=None):
        try:
            page.pop_dialog()
        except Exception:
            pass

    rows: list[ft.Control] = [
        _row(
            ft.Icons.CHAT_BUBBLE_OUTLINE_ROUNDED,
            "助手额度",
            f"每日上限 {DAILY_PREMIUM_CREDITS if is_premium else DAILY_FREE_CREDITS} · 00:00 UTC 重置",
            balance_text,
        ),
        ft.Divider(
            height=1,
            thickness=1,
            color=ft.Colors.with_opacity(0.18, ft.Colors.OUTLINE),
        ),
        _cost_row("智能助手模型步数", credit_word(COST_STEP)),
        ft.Divider(
            height=1,
            thickness=1,
            color=ft.Colors.with_opacity(0.18, ft.Colors.OUTLINE),
        ),
        _cost_row("应用内其他全部功能", "free"),
    ]

    if not is_premium and CHANNEL != "play":
        actions: list[ft.Control] = [
            ft.TextButton(
                f"升级获取每日 {DAILY_PREMIUM_CREDITS} 额度",
                icon=ft.Icons.WORKSPACE_PREMIUM_ROUNDED,
                icon_color=ft.Colors.PRIMARY,
                on_click=lambda e: _open_premium(),
            )
        ]
    else:
        actions = []

    content = ft.Column(
        [
            *rows,
            *actions,
        ],
        spacing=tokens.SPACE_XS,
        tight=True,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
    )

    dlg = ft.AlertDialog(
        title=ft.Text("助手额度", font_family="Outfit"),
        content=ft.Container(
            content=content, width=340, padding=ft.Padding(4, 8, 4, 4)
        ),
        actions=[ft.TextButton("关闭", on_click=_close)],
    )
    page.show_dialog(dlg)
