"""Data & storage settings section with Clear Local Data confirmation dialog."""

from __future__ import annotations

import logging

import flet as ft

from core import constants, tokens
from core.notifications import show_notification
from core.styles import glass_card, section_header, tip_text

logger = logging.getLogger(__name__)


def build_data_section(page: ft.Page, state, services) -> ft.Column:
    """Build the Data & Storage settings section with cache reset."""

    def _open_clear_data_dialog(e=None):
        def _close(e=None):
            page.pop_dialog()

        async def _do_clear():
            page.pop_dialog()
            try:
                # Delete local preferences without wiping Google credentials
                for key in [
                    constants.STORAGE_THEME,
                    constants.STORAGE_DEFAULT_GPU,
                    constants.STORAGE_DEFAULT_TPU,
                    constants.STORAGE_DEFAULT_HIGH_MEM,
                    constants.STORAGE_DEFAULT_TIMEOUT,
                    constants.STORAGE_DEFAULT_ENV,
                    constants.STORAGE_KEEP_ALIVE_ON_DISCONNECT,
                    constants.STORAGE_LOG_FORMAT,
                    constants.STORAGE_LOGTOSTDERR,
                    constants.STORAGE_DRIVE_MOUNT_PATH,
                ]:
                    try:
                        await services.storage.delete(key)
                    except Exception:
                        logger.exception("Suppressed exception")
                show_notification(page, "✅ 已清除本地偏好与缓存。")
            except Exception as ex:
                show_notification(page, f"❌ 清除失败: {ex}", is_error=True)

        dialog = ft.AlertDialog(
            title=ft.Text("确认清除所有本地数据?"),
            content=ft.Text(
                "此操作将重置已保存的偏好、超时及默认硬件配置。您的 Google 账号登录状态与当前 Colab 会话不受影响。",
                size=tokens.FONT_SM,
            ),
            actions=[
                ft.TextButton("取消", on_click=_close),
                ft.FilledButton(
                    "清除",
                    style=ft.ButtonStyle(
                        bgcolor=ft.Colors.ERROR,
                        color=ft.Colors.WHITE,
                    ),
                    on_click=lambda e: page.run_task(_do_clear),
                ),
            ],
        )
        page.show_dialog(dialog)

    return ft.Column(
        controls=[
            section_header("数据与存储"),
            glass_card(
                ft.Column(
                    controls=[
                        ft.Row(
                            controls=[
                                ft.Icon(
                                    ft.Icons.DELETE_SWEEP_ROUNDED,
                                    size=tokens.ICON_LG,
                                    color=ft.Colors.ERROR,
                                ),
                                ft.Column(
                                    controls=[
                                        ft.Text(
                                            "清除本地数据",
                                            size=tokens.FONT_MD,
                                            weight=ft.FontWeight.W_500,
                                        ),
                                        tip_text(
                                            "重置本地偏好设置、缓存与默认硬件配置"
                                        ),
                                    ],
                                    spacing=tokens.SPACE_XXS,
                                    expand=True,
                                ),
                                ft.OutlinedButton(
                                    "清除",
                                    style=ft.ButtonStyle(color=ft.Colors.ERROR),
                                    on_click=_open_clear_data_dialog,
                                ),
                            ],
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            spacing=tokens.SPACE_LG,
                        ),
                    ],
                ),
                margin=ft.Margin(
                    tokens.SPACE_LG,
                    tokens.SPACE_XS,
                    tokens.SPACE_LG,
                    tokens.SPACE_XS,
                ),
            ),
        ],
        spacing=0,
    )
