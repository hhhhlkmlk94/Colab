"""Hardware defaults settings section — ported from views/settings/hardware_section.py."""

from __future__ import annotations

import flet as ft

from core import constants, tokens
from core.styles import glass_card, section_header, tip_text


def build_hardware_section(page: ft.Page, state, services) -> ft.Column:
    """Build hardware defaults section matching 1:1 original layout and tiers."""

    async def _on_gpu_default(e):
        state.default_gpu = e.control.value or ""
        await services.storage.set(constants.STORAGE_DEFAULT_GPU, state.default_gpu)

    async def _on_tpu_default(e):
        state.default_tpu = e.control.value or ""
        await services.storage.set(constants.STORAGE_DEFAULT_TPU, state.default_tpu)

    async def _on_high_mem_default(e):
        state.default_high_mem = bool(e.control.value)
        await services.storage.set(
            constants.STORAGE_DEFAULT_HIGH_MEM,
            "true" if state.default_high_mem else "false",
        )

    return ft.Column(
        controls=[
            section_header("默认硬件"),
            glass_card(
                ft.Column(
                    controls=[
                        # Default GPU row
                        ft.Row(
                            controls=[
                                ft.Icon(
                                    ft.Icons.DEVELOPER_BOARD_ROUNDED,
                                    size=tokens.ICON_LG,
                                    color=ft.Colors.ON_SURFACE_VARIANT,
                                ),
                                ft.Column(
                                    controls=[
                                        ft.Text(
                                            "默认 GPU",
                                            size=tokens.FONT_MD,
                                            weight=ft.FontWeight.W_500,
                                        ),
                                        tip_text(
                                            "新建会话时预选的 GPU 型号"
                                        ),
                                    ],
                                    spacing=tokens.SPACE_XXS,
                                    expand=True,
                                ),
                                ft.Dropdown(
                                    value=state.default_gpu or "",
                                    options=[
                                        ft.dropdown.Option("", "无 (仅 CPU)"),
                                        ft.dropdown.Option("T4", "T4 · 免费"),
                                        ft.dropdown.Option("L4", "L4 · Pro"),
                                        ft.dropdown.Option("G4", "G4 · Pro"),
                                        ft.dropdown.Option("A100", "A100 · Pro+"),
                                        ft.dropdown.Option("H100", "H100 · Pro+"),
                                    ],
                                    width=tokens.INPUT_WIDTH_LG,
                                    border=ft.OutlineInputBorder(
                                        border_radius=tokens.RADIUS_MD
                                    ),
                                    text_size=tokens.FONT_SM,
                                    on_select=lambda e: page.run_task(
                                        _on_gpu_default, e
                                    ),
                                ),
                            ],
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            spacing=tokens.SPACE_LG,
                        ),
                        ft.Divider(height=tokens.SPACE_SM),
                        # Default TPU row
                        ft.Row(
                            controls=[
                                ft.Icon(
                                    ft.Icons.BOLT_ROUNDED,
                                    size=tokens.ICON_LG,
                                    color=ft.Colors.ON_SURFACE_VARIANT,
                                ),
                                ft.Column(
                                    controls=[
                                        ft.Text(
                                            "默认 TPU",
                                            size=tokens.FONT_MD,
                                            weight=ft.FontWeight.W_500,
                                        ),
                                        tip_text(
                                            "新建会话时预选的 TPU 型号"
                                        ),
                                    ],
                                    spacing=tokens.SPACE_XXS,
                                    expand=True,
                                ),
                                ft.Dropdown(
                                    value=state.default_tpu or "",
                                    options=[
                                        ft.dropdown.Option("", "无"),
                                        ft.dropdown.Option("v5e1", "v5e1 · 免费"),
                                        ft.dropdown.Option("v6e1", "v6e1 · Pro"),
                                    ],
                                    width=tokens.INPUT_WIDTH_LG,
                                    border=ft.OutlineInputBorder(
                                        border_radius=tokens.RADIUS_MD
                                    ),
                                    text_size=tokens.FONT_SM,
                                    on_select=lambda e: page.run_task(
                                        _on_tpu_default, e
                                    ),
                                ),
                            ],
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            spacing=tokens.SPACE_LG,
                        ),
                        ft.Divider(height=tokens.SPACE_SM),
                        # Default High-RAM shape row
                        ft.Row(
                            controls=[
                                ft.Icon(
                                    ft.Icons.MEMORY_ROUNDED,
                                    size=tokens.ICON_LG,
                                    color=ft.Colors.ON_SURFACE_VARIANT,
                                ),
                                ft.Column(
                                    controls=[
                                        ft.Text(
                                            "高内存  ·  仅限 Pro/Pro+",
                                            size=tokens.FONT_MD,
                                            weight=ft.FontWeight.W_500,
                                        ),
                                        tip_text(
                                            "新建会话时预选高内存配置，需要 Colab Pro 或 Pro+ 权限。"
                                        ),
                                    ],
                                    spacing=tokens.SPACE_XXS,
                                    expand=True,
                                ),
                                ft.Switch(
                                    value=bool(state.default_high_mem),
                                    on_change=lambda e: page.run_task(
                                        _on_high_mem_default, e
                                    ),
                                ),
                            ],
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            spacing=tokens.SPACE_LG,
                        ),
                    ],
                    spacing=tokens.SPACE_SM,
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


__all__ = ["build_hardware_section"]
