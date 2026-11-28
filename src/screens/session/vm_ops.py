"""VM operations for Colab sessions (mount drive, auth GCP, restart, stop)."""

from __future__ import annotations

import asyncio
import logging

import flet as ft

from core import tokens
from core.theme import AppColors

logger = logging.getLogger("colab")


def _close_active_auth(page: ft.Page):
    try:
        page.pop_dialog()
    except Exception:
        logger.exception("Suppressed exception")


async def on_mount_drive(
    page: ft.Page,
    session_name: str,
    colab_service,
    state,
    snack=None,
    stdin_hook=None,
):
    dialog = ft.AlertDialog(
        title=ft.Text("正在挂载 Google 云盘..."),
        content=ft.Column(
            [
                ft.Row(
                    [
                        ft.ProgressRing(
                            width=tokens.SPINNER_MD,
                            height=tokens.SPINNER_MD,
                            stroke_width=3,
                        ),
                        ft.Text(
                            "正在虚拟机上初始化挂载...",
                            size=tokens.FONT_SM,
                            weight=ft.FontWeight.W_500,
                        ),
                    ],
                    spacing=tokens.SPACE_MD,
                ),
                ft.Text(
                    "请稍候，Colab 正在检查或挂载您的 Google 云盘...",
                    size=tokens.FONT_XS,
                    color=ft.Colors.ON_SURFACE_VARIANT,
                ),
            ],
            tight=True,
            spacing=tokens.SPACE_SM,
        ),
        actions=[ft.TextButton("取消", on_click=lambda e: _close_active_auth(page))],
        modal=True,
    )
    page.show_dialog(dialog)

    def _output_handler(out):
        if snack:
            msg = out if isinstance(out, str) else out.get("text", "")
            msg = msg.strip()
            if msg:
                line = msg.split("\n")[-1] if "\n" in msg else msg
                page.loop.call_soon_threadsafe(snack, f"Drive: {line[:120]}")

    try:
        ok = await colab_service.mount_drive(
            session_name,
            path=state.drive_mount_path,
            auth_method=state.auth_method,
            on_output=_output_handler,
            stdin_hook=stdin_hook,
        )
        if not ok:
            raise RuntimeError(
                "云盘挂载未完成，请检查授权后重试。"
            )
        if dialog.open:
            dialog.title = ft.Text("操作成功")
            dialog.content = ft.Row(
                [
                    ft.Icon(
                        ft.Icons.CHECK_CIRCLE_ROUNDED,
                        color=AppColors.SUCCESS,
                        size=tokens.ICON_LG,
                    ),
                    ft.Text(
                        f"云盘已挂载至 {state.drive_mount_path}",
                        size=tokens.FONT_SM,
                        weight=ft.FontWeight.BOLD,
                    ),
                ],
                spacing=tokens.SPACE_SM,
            )
            dialog.actions = [
                ft.FilledButton("完成", on_click=lambda e: _close_active_auth(page))
            ]
            dialog.update()

            async def _auto_close():
                await asyncio.sleep(1.5)
                _close_active_auth(page)

            page.run_task(_auto_close)
    except Exception as ex:
        logger.exception("Mount Drive failed")
        if dialog.open:
            dialog.title = ft.Text("操作失败")
            dialog.content = ft.Row(
                [
                    ft.Icon(
                        ft.Icons.ERROR_ROUNDED,
                        color=AppColors.ERROR,
                        size=tokens.ICON_LG,
                    ),
                    ft.Text(f"错误: {ex}", size=tokens.FONT_SM),
                ],
                spacing=tokens.SPACE_SM,
            )
            dialog.actions = [
                ft.FilledButton("关闭", on_click=lambda e: _close_active_auth(page))
            ]
            dialog.update()


async def on_auth_gcp(
    page: ft.Page,
    session_name: str,
    colab_service,
    state,
    snack=None,
    stdin_hook=None,
):
    dialog = ft.AlertDialog(
        title=ft.Text("正在进行 GCP 认证..."),
        content=ft.Column(
            [
                ft.Row(
                    [
                        ft.ProgressRing(
                            width=tokens.SPINNER_MD,
                            height=tokens.SPINNER_MD,
                            stroke_width=3,
                        ),
                        ft.Text(
                            "正在虚拟机上发起 GCP 认证...",
                            size=tokens.FONT_SM,
                            weight=ft.FontWeight.W_500,
                        ),
                    ],
                    spacing=tokens.SPACE_MD,
                ),
                ft.Text(
                    "请稍候，Colab 正在检查或配置您的凭据...",
                    size=tokens.FONT_XS,
                    color=ft.Colors.ON_SURFACE_VARIANT,
                ),
            ],
            tight=True,
            spacing=tokens.SPACE_SM,
        ),
        actions=[ft.TextButton("取消", on_click=lambda e: _close_active_auth(page))],
        modal=True,
    )
    page.show_dialog(dialog)

    def _output_handler(out):
        if snack:
            msg = out if isinstance(out, str) else out.get("text", "")
            msg = msg.strip()
            if msg:
                line = msg.split("\n")[-1] if "\n" in msg else msg
                page.loop.call_soon_threadsafe(snack, f"Auth GCP: {line[:120]}")

    try:
        ok = await colab_service.auth_gcp_on_vm(
            session_name,
            auth_method=state.auth_method,
            on_output=_output_handler,
            stdin_hook=stdin_hook,
        )
        if not ok:
            raise RuntimeError("GCP 认证未完成，请重试。")
        if dialog.open:
            dialog.title = ft.Text("操作成功")
            dialog.content = ft.Row(
                [
                    ft.Icon(
                        ft.Icons.CHECK_CIRCLE_ROUNDED,
                        color=AppColors.SUCCESS,
                        size=tokens.ICON_LG,
                    ),
                    ft.Text(
                        "虚拟机 GCP 认证成功",
                        size=tokens.FONT_SM,
                        weight=ft.FontWeight.BOLD,
                    ),
                ],
                spacing=tokens.SPACE_SM,
            )
            dialog.actions = [
                ft.FilledButton("完成", on_click=lambda e: _close_active_auth(page))
            ]
            dialog.update()

            async def _auto_close():
                await asyncio.sleep(1.5)
                _close_active_auth(page)

            page.run_task(_auto_close)
    except Exception as ex:
        logger.exception("Auth GCP failed")
        if dialog.open:
            dialog.title = ft.Text("操作失败")
            dialog.content = ft.Row(
                [
                    ft.Icon(
                        ft.Icons.ERROR_ROUNDED,
                        color=AppColors.ERROR,
                        size=tokens.ICON_LG,
                    ),
                    ft.Text(f"错误: {ex}", size=tokens.FONT_SM),
                ],
                spacing=tokens.SPACE_SM,
            )
            dialog.actions = [
                ft.FilledButton("关闭", on_click=lambda e: _close_active_auth(page))
            ]
            dialog.update()
