"""Onboarding presentation slides for Colab."""

from __future__ import annotations

import flet as ft

from components.brand_header import build_brand_header
from core import constants, tokens
from core.theme import AppColors


def feature_row(icon, title: str, subtitle: str) -> ft.Container:
    """Feature row with icon badge and title/subtitle."""
    return ft.Container(
        content=ft.Row(
            controls=[
                ft.Container(
                    content=ft.Icon(icon, size=tokens.ICON_XL, color=ft.Colors.PRIMARY),
                    width=tokens.CARD_ICON_CONTAINER,
                    height=tokens.CARD_ICON_CONTAINER,
                    border_radius=tokens.RADIUS_MD,
                    bgcolor=ft.Colors.with_opacity(0.1, ft.Colors.PRIMARY),
                    alignment=ft.Alignment.CENTER,
                ),
                ft.Column(
                    controls=[
                        ft.Text(title, size=tokens.FONT_LG, weight=ft.FontWeight.W_600),
                        ft.Text(
                            subtitle,
                            size=tokens.FONT_SM,
                            color=ft.Colors.ON_SURFACE_VARIANT,
                        ),
                    ],
                    spacing=tokens.SPACE_XXS,
                    expand=True,
                ),
            ],
            spacing=tokens.SPACE_LG,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        padding=ft.Padding(0, tokens.SPACE_SM, 0, tokens.SPACE_SM),
    )


def build_page_1() -> ft.Column:
    """Slide 1: Brand welcome and core capabilities."""
    return ft.Column(
        controls=[
            build_brand_header(),
            ft.Container(height=tokens.SPACE_MD),
            feature_row(
                ft.Icons.CODE_ROUNDED,
                "交互式笔记本",
                "编写、管理并运行代码单元格，实时查看输出",
            ),
            feature_row(
                ft.Icons.TERMINAL_ROUNDED,
                "原生 PTY 终端",
                "直接接入云端运行时的交互式 Linux Bash 终端",
            ),
            feature_row(
                ft.Icons.FOLDER_ROUNDED,
                "云端文件管理",
                "上传、下载与管理远程工作区的文件和目录",
            ),
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=tokens.SPACE_SM,
        scroll=ft.ScrollMode.AUTO,
    )


def build_page_2() -> ft.Column:
    """Slide 2: How it works and free-tier hardware guide."""
    return ft.Column(
        controls=[
            ft.Container(height=tokens.SPACE_LG),
            ft.Icon(
                ft.Icons.ROCKET_LAUNCH_ROUNDED,
                size=tokens.ICON_XXXL,
                color=ft.Colors.PRIMARY,
            ),
            ft.Text(
                "使用方式",
                size=tokens.FONT_XXL,
                weight=ft.FontWeight.W_700,
                text_align=ft.TextAlign.CENTER,
            ),
            ft.Container(height=tokens.SPACE_SM),
            feature_row(
                ft.Icons.ADD_CIRCLE_OUTLINE_ROUNDED,
                "1. 连接会话",
                "启动 CPU (免费)、GPU (T4/A100/H100) 或 TPU 运行时。",
            ),
            feature_row(
                ft.Icons.NOTE_ADD_ROUNDED,
                "2. 运行代码",
                "在笔记本视图中编辑并运行交互式代码块。",
            ),
            feature_row(
                ft.Icons.TERMINAL_ROUNDED,
                "3. 执行终端命令",
                "在终端中执行 Bash 脚本、克隆 Git 仓库或运行命令行工具。",
            ),
            feature_row(
                ft.Icons.CLOUD_SYNC_ROUNDED,
                "4. 同步文件",
                "浏览目录结构、下载结果或上传数据集。",
            ),
            ft.Container(height=tokens.SPACE_SM),
            ft.Container(
                content=ft.Text(
                    "💡 CPU 会话永久免费。免费版的 GPU/TPU 存在用量限制，高内存需 Colab Pro/Pro+。可在「设置 → 账号」查看计算单元余额。",
                    size=tokens.FONT_SM,
                    color=ft.Colors.ON_SURFACE_VARIANT,
                    text_align=ft.TextAlign.CENTER,
                ),
                padding=ft.Padding(
                    tokens.SPACE_LG,
                    tokens.SPACE_MD,
                    tokens.SPACE_LG,
                    tokens.SPACE_MD,
                ),
                bgcolor=ft.Colors.with_opacity(0.05, ft.Colors.ON_SURFACE),
                border_radius=tokens.RADIUS_MD,
            ),
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=tokens.SPACE_SM,
        scroll=ft.ScrollMode.AUTO,
    )


def build_page_3(
    auth_code_ref: ft.Ref,
    auth_code_val: str,
    on_auth_code_change,
    show_verify: bool,
    auth_status: str,
    auth_status_color,
    is_loading_auth: bool,
    on_start_auth,
    on_submit_code,
) -> ft.Column:
    """Slide 3: Google Sign-In with status badge and browser guidance."""
    return ft.Column(
        controls=[
            ft.Container(height=tokens.SPACE_LG),
            ft.Icon(
                ft.Icons.LOCK_OPEN_ROUNDED,
                size=tokens.ICON_XXXL,
                color=ft.Colors.PRIMARY,
            ),
            ft.Text(
                "登录 Google 账号",
                size=tokens.FONT_XXL,
                weight=ft.FontWeight.W_700,
                text_align=ft.TextAlign.CENTER,
            ),
            ft.Text(
                "需要登录以创建和管理 Colab Shell 会话",
                size=tokens.FONT_SM,
                color=ft.Colors.ON_SURFACE_VARIANT,
                text_align=ft.TextAlign.CENTER,
            ),
            ft.Container(height=tokens.SPACE_MD),
            # Reassuring CLI engine status badge
            ft.Container(
                content=ft.Row(
                    controls=[
                        ft.Icon(
                            ft.Icons.CHECK_CIRCLE_ROUNDED,
                            size=tokens.ICON_MD,
                            color=AppColors.SUCCESS,
                        ),
                        ft.Text(
                            "Colab CLI 已就绪",
                            size=tokens.FONT_SM,
                            weight=ft.FontWeight.W_500,
                        ),
                    ],
                    spacing=tokens.SPACE_SM,
                ),
                padding=ft.Padding(
                    tokens.SPACE_LG,
                    tokens.SPACE_MD,
                    tokens.SPACE_LG,
                    tokens.SPACE_MD,
                ),
                bgcolor=ft.Colors.with_opacity(0.05, ft.Colors.ON_SURFACE),
                border_radius=tokens.RADIUS_MD,
            ),
            ft.Container(height=tokens.SPACE_MD),
            # Critical in-app browser guidance note
            ft.Container(
                content=ft.Text(
                    "💡 提示: 即将打开浏览器授权页面，复制授权码后点击左上角关闭按钮返回应用即可。",
                    size=tokens.FONT_XS,
                    color=AppColors.WARNING,
                    text_align=ft.TextAlign.CENTER,
                ),
                padding=ft.Padding(tokens.SPACE_SM, 0, tokens.SPACE_SM, 0),
                width=360,
                alignment=ft.Alignment.CENTER,
            ),
            ft.Container(height=tokens.SPACE_XS),
            ft.Container(
                content=ft.Column(
                    controls=[
                        ft.FilledButton(
                            content=constants.LBL_SIGN_IN,
                            icon=ft.Icons.LOGIN_ROUNDED,
                            width=300,
                            height=46,
                            # A label built as a bare ft.Text inside a tonal
                            # button is painted by the Material text color, not
                            # the button's own foreground, which is how the
                            # Verify Code label ended up grey on this slide.
                            # Passing the string lets the button paint itself;
                            # only typography is declared here, never a colour.
                            style=ft.ButtonStyle(
                                padding=ft.Padding(
                                    tokens.SPACE_LG,
                                    tokens.SPACE_SM,
                                    tokens.SPACE_LG,
                                    tokens.SPACE_SM,
                                ),
                                text_style=ft.TextStyle(
                                    size=tokens.FONT_MD,
                                    weight=ft.FontWeight.W_600,
                                ),
                            ),
                            disabled=is_loading_auth,
                            on_click=on_start_auth,
                        ),
                        ft.Container(
                            content=ft.TextField(
                                ref=auth_code_ref,
                                value=auth_code_val,
                                label="粘贴授权码",
                                prefix_icon=ft.Icons.KEY_ROUNDED,
                                border=ft.OutlineInputBorder(
                                    border_radius=tokens.RADIUS_MD
                                ),
                                text_size=tokens.FONT_MD,
                                visible=show_verify,
                                on_change=on_auth_code_change,
                                on_submit=on_submit_code,
                            ),
                            width=300,
                            visible=show_verify,
                        ),
                        ft.FilledButton(
                            content="验证授权码",
                            icon=ft.Icons.VERIFIED_ROUNDED,
                            visible=show_verify,
                            # Stays disabled until the code field has something
                            # in it, the same rule "Get Started" follows on the
                            # last slide: a button for an empty field can only
                            # answer "paste something first".
                            disabled=is_loading_auth
                            or not (auth_code_val or "").strip(),
                            width=300,
                            height=46,
                            style=ft.ButtonStyle(
                                text_style=ft.TextStyle(
                                    size=tokens.FONT_MD,
                                    weight=ft.FontWeight.W_600,
                                ),
                            ),
                            on_click=on_submit_code,
                        ),
                    ],
                    spacing=tokens.SPACE_MD,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                ),
                alignment=ft.Alignment.CENTER,
            ),
            ft.Text(
                value=auth_status,
                size=tokens.FONT_SM,
                color=auth_status_color,
                text_align=ft.TextAlign.CENTER,
                visible=bool(auth_status),
            ),
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=tokens.SPACE_SM,
        scroll=ft.ScrollMode.AUTO,
    )
