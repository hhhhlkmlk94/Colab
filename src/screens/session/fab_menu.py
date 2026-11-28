"""Floating Action Button and overflow menu for the Session screen.

A mini FAB wrapping a PopupMenuButton (SpanInsight pattern). The menu is
context-aware: notebook actions on the Notebook tab, terminal actions on the
Terminal tab, with shared session actions (Manage Files, Restart, Stop) on
both — replacing the old bottom action row.
"""

from __future__ import annotations

import flet as ft

from core import tokens


def _item(
    content: str, icon, on_click, checked: bool | None = None
) -> ft.PopupMenuItem:
    return ft.PopupMenuItem(
        content=content, icon=icon, on_click=on_click, checked=checked
    )


def _header(label: str) -> ft.PopupMenuItem:
    return ft.PopupMenuItem(
        content=ft.Text(label, weight=ft.FontWeight.BOLD), disabled=True
    )


def build_session_fab(
    mode: str = "notebook",
    has_session: bool = True,
    has_cells: bool = False,
    # Notebook actions
    on_export_ipynb=None,
    on_import_ipynb=None,
    on_clear_all=None,
    on_rename_notebook=None,
    # Shared session actions
    on_manage_files=None,
    on_mount_drive=None,
    on_auth_gcp=None,
    on_open_browser=None,
    on_view_logs=None,
    on_restart=None,
    on_stop=None,
    # Terminal actions
    on_new_terminal=None,
    on_clear_terminal=None,
    on_copy=None,
    on_copy_all=None,
    on_paste=None,
    # Terminal settings (FAB inherits the flet_terminal settings menu)
    term_settings: dict | None = None,
    on_term_theme=None,
    on_term_zoom_in=None,
    on_term_zoom_out=None,
    on_term_zoom_reset=None,
    on_term_toggle_blink=None,
    on_term_toggle_search=None,
    # AI (only shown when the relevant handler is passed)
    on_ai_explain=None,
    on_ai_explain_cell=None,
    on_open_assistant=None,
) -> ft.FloatingActionButton | None:
    """Constructs the floating action button with contextual popup menu items."""
    if not has_session:
        return None

    menu_items: list[ft.PopupMenuItem] = []

    if mode == "terminal":
        ts = term_settings or {}
        menu_items.extend(
            [
                _item("新建终端", ft.Icons.ADD_ROUNDED, on_new_terminal),
                _item("复制选中内容", ft.Icons.COPY_ALL_ROUNDED, on_copy),
                _item("复制全部输出", ft.Icons.COPY_ALL_ROUNDED, on_copy_all),
                _item("粘贴", ft.Icons.CONTENT_PASTE_ROUNDED, on_paste),
                _item("清空终端", ft.Icons.CLEAR_ALL_ROUNDED, on_clear_terminal),
                ft.PopupMenuItem(),
                _header("终端配色"),
                _item(
                    "Dracula",
                    ft.Icons.DARK_MODE_ROUNDED,
                    lambda e: on_term_theme("Dracula") if on_term_theme else None,
                    ts.get("theme") == "Dracula",
                ),
                _item(
                    "JetBrains Dark",
                    ft.Icons.CODE_ROUNDED,
                    lambda e: (
                        on_term_theme("JetBrains Dark") if on_term_theme else None
                    ),
                    ts.get("theme") == "JetBrains Dark",
                ),
                _item(
                    "Matrix Green",
                    ft.Icons.GRID_ON_ROUNDED,
                    lambda e: on_term_theme("Matrix Green") if on_term_theme else None,
                    ts.get("theme") == "Matrix Green",
                ),
                _item(
                    "Colab Light",
                    ft.Icons.LIGHT_MODE_ROUNDED,
                    lambda e: on_term_theme("Colab Light") if on_term_theme else None,
                    ts.get("theme") == "Colab Light",
                ),
                ft.PopupMenuItem(),
                _header("字体缩放"),
                _item("放大", ft.Icons.ADD_ROUNDED, on_term_zoom_in),
                _item("缩小", ft.Icons.REMOVE_ROUNDED, on_term_zoom_out),
                _item(
                    f"重置缩放 ({int(ts.get('zoom', 11))}px)",
                    ft.Icons.FIT_SCREEN_ROUNDED,
                    on_term_zoom_reset,
                ),
                ft.PopupMenuItem(),
                _header("开关选项"),
                _item(
                    "光标闪烁",
                    ft.Icons.VISIBILITY_ROUNDED,
                    on_term_toggle_blink,
                    ts.get("blink", True),
                ),
                _item(
                    "搜索栏",
                    ft.Icons.SEARCH_ROUNDED,
                    on_term_toggle_search,
                    ts.get("search", False),
                ),
            ]
        )
    else:
        # Import is always available — you can import a notebook into an empty
        # one. Export and Clear All are only meaningful once cells exist.
        menu_items.append(
            _item("导入 .ipynb / .py", ft.Icons.UPLOAD_FILE_ROUNDED, on_import_ipynb)
        )
        menu_items.append(
            _item("重命名笔记本", ft.Icons.EDIT_ROUNDED, on_rename_notebook)
        )
        if has_cells:
            menu_items.extend(
                [
                    _item(
                        "导出笔记本…", ft.Icons.DOWNLOAD_ROUNDED, on_export_ipynb
                    ),
                    _item(
                        "清空所有输出",
                        ft.Icons.DELETE_SWEEP_ROUNDED,
                        on_clear_all,
                    ),
                ]
            )
        menu_items.extend(
            [
                _item("挂载云盘", ft.Icons.ADD_TO_DRIVE_ROUNDED, on_mount_drive),
                _item("GCP 认证", ft.Icons.SECURITY_ROUNDED, on_auth_gcp),
                _item(
                    "在浏览器中打开", ft.Icons.OPEN_IN_BROWSER_ROUNDED, on_open_browser
                ),
                _item("查看日志", ft.Icons.HISTORY_ROUNDED, on_view_logs),
            ]
        )

    menu_items.append(_item("管理文件", ft.Icons.FOLDER_ROUNDED, on_manage_files))
    menu_items.extend(
        [
            _item("重启内核", ft.Icons.REFRESH_ROUNDED, on_restart),
            _item("停止会话", ft.Icons.STOP_CIRCLE_ROUNDED, on_stop),
        ]
    )

    # The AI group only exists when the caller passes a handler, so an
    # AI-off session shows a menu with no dead entries in it.
    ai: list[ft.PopupMenuItem] = []
    if mode == "terminal" and on_ai_explain:
        ai.append(
            _item(
                "用 AI 解释终端",
                ft.Icons.AUTO_AWESOME_OUTLINED,
                on_ai_explain,
            )
        )
    elif mode != "terminal" and on_ai_explain_cell:
        ai.append(
            _item(
                "向 AI 询问此单元格",
                ft.Icons.AUTO_AWESOME_OUTLINED,
                on_ai_explain_cell,
            )
        )
    ai.append(_item("打开智能助手", tokens.ASSISTANT_ICON, on_open_assistant))
    if any(ai):
        menu_items.append(ft.PopupMenuItem())
        menu_items.extend(ai)

    return ft.FloatingActionButton(
        content=ft.PopupMenuButton(
            items=menu_items,
            icon=ft.Icons.MORE_VERT_ROUNDED,
            icon_color=ft.Colors.WHITE,
            icon_size=tokens.ICON_MD,
        ),
        bgcolor=ft.Colors.PRIMARY,
        mini=True,
        tooltip="会话操作",
    )
