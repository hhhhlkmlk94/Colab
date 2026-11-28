"""Test that FAB correctly filters actions by mode (notebook vs terminal)."""

import sys
from pathlib import Path

_SRC = Path(__file__).resolve().parents[2] / "src"
if str(_SRC) not in sys.path:
    sys.path.insert(0, str(_SRC))

from screens.session.fab_menu import build_session_fab


def _get_menu_items(fab):
    """Extract menu item labels from a FAB."""
    if fab is None:
        return []
    return [
        item.content
        for item in fab.content.items
        if hasattr(item, 'content') and isinstance(item.content, str)
    ]


def test_notebook_mode_excludes_terminal_actions():
    """Notebook mode should not show terminal-specific actions."""
    fab = build_session_fab(
        mode="notebook",
        has_session=True,
        has_cells=True,
        on_new_terminal=lambda e: None,
        on_clear_terminal=lambda e: None,
        on_copy=lambda e: None,
        on_paste=lambda e: None,
        on_term_theme=lambda e: None,
        on_term_zoom_in=lambda e: None,
        on_term_zoom_out=lambda e: None,
        on_term_zoom_reset=lambda e: None,
        on_term_toggle_blink=lambda e: None,
        on_term_toggle_search=lambda e: None,
        on_export_ipynb=lambda e: None,
        on_import_ipynb=lambda e: None,
        on_clear_all=lambda e: None,
        on_rename_notebook=lambda e: None,
        on_manage_files=lambda e: None,
        on_mount_drive=lambda e: None,
        on_auth_gcp=lambda e: None,
        on_open_browser=lambda e: None,
        on_view_logs=lambda e: None,
        on_restart=lambda e: None,
        on_stop=lambda e: None,
        on_ai_explain=lambda e: None,
        on_ai_explain_cell=lambda e: None,
        on_open_assistant=lambda e: None,
    )
    
    items = _get_menu_items(fab)
    
    # Terminal actions should NOT be in notebook mode
    assert "新建终端" not in items, "Notebook mode should not show '新建终端'"
    assert "复制选中内容" not in items, "Notebook mode should not show '复制选中内容'"
    assert "粘贴" not in items, "Notebook mode should not show '粘贴'"
    assert "清空终端" not in items, "Notebook mode should not show '清空终端'"
    
    # Notebook actions SHOULD be in notebook mode
    assert "导入 .ipynb / .py" in items, "Notebook mode should show '导入 .ipynb / .py'"
    assert "重命名笔记本" in items, "Notebook mode should show '重命名笔记本'"
    assert "导出笔记本…" in items, "Notebook mode should show '导出笔记本…'"
    assert "清空所有输出" in items, "Notebook mode should show '清空所有输出'"


def test_terminal_mode_excludes_notebook_actions():
    """Terminal mode should not show notebook-specific actions."""
    fab = build_session_fab(
        mode="terminal",
        has_session=True,
        has_cells=True,
        on_new_terminal=lambda e: None,
        on_clear_terminal=lambda e: None,
        on_copy=lambda e: None,
        on_paste=lambda e: None,
        on_term_theme=lambda e: None,
        on_term_zoom_in=lambda e: None,
        on_term_zoom_out=lambda e: None,
        on_term_zoom_reset=lambda e: None,
        on_term_toggle_blink=lambda e: None,
        on_term_toggle_search=lambda e: None,
        on_export_ipynb=lambda e: None,
        on_import_ipynb=lambda e: None,
        on_clear_all=lambda e: None,
        on_rename_notebook=lambda e: None,
        on_manage_files=lambda e: None,
        on_mount_drive=lambda e: None,
        on_auth_gcp=lambda e: None,
        on_open_browser=lambda e: None,
        on_view_logs=lambda e: None,
        on_restart=lambda e: None,
        on_stop=lambda e: None,
        on_ai_explain=lambda e: None,
        on_ai_explain_cell=lambda e: None,
        on_open_assistant=lambda e: None,
    )
    
    items = _get_menu_items(fab)
    
    # Notebook actions should NOT be in terminal mode
    assert "导入 .ipynb / .py" not in items, "Terminal mode should not show '导入 .ipynb / .py'"
    assert "重命名笔记本" not in items, "Terminal mode should not show '重命名笔记本'"
    assert "导出笔记本…" not in items, "Terminal mode should not show '导出笔记本…'"
    assert "清空所有输出" not in items, "Terminal mode should not show '清空所有输出'"
    
    # Terminal actions SHOULD be in terminal mode
    assert "新建终端" in items, "Terminal mode should show '新建终端'"
    assert "复制选中内容" in items, "Terminal mode should show '复制选中内容'"
    assert "粘贴" in items, "Terminal mode should show '粘贴'"
    assert "清空终端" in items, "Terminal mode should show '清空终端'"


def test_shared_actions_appear_in_both_modes():
    """Shared actions (Manage Files, Restart, Stop) should appear in both modes."""
    for mode in ["notebook", "terminal"]:
        fab = build_session_fab(
            mode=mode,
            has_session=True,
            has_cells=True,
            on_new_terminal=lambda e: None,
            on_clear_terminal=lambda e: None,
            on_copy=lambda e: None,
            on_paste=lambda e: None,
            on_term_theme=lambda e: None,
            on_term_zoom_in=lambda e: None,
            on_term_zoom_out=lambda e: None,
            on_term_zoom_reset=lambda e: None,
            on_term_toggle_blink=lambda e: None,
            on_term_toggle_search=lambda e: None,
            on_export_ipynb=lambda e: None,
            on_import_ipynb=lambda e: None,
            on_clear_all=lambda e: None,
            on_rename_notebook=lambda e: None,
            on_manage_files=lambda e: None,
            on_mount_drive=lambda e: None,
            on_auth_gcp=lambda e: None,
            on_open_browser=lambda e: None,
            on_view_logs=lambda e: None,
            on_restart=lambda e: None,
            on_stop=lambda e: None,
            on_ai_explain=lambda e: None,
            on_ai_explain_cell=lambda e: None,
            on_open_assistant=lambda e: None,
        )
        
        items = _get_menu_items(fab)
        
        # Shared actions should be in both modes
        assert "管理文件" in items, f"{mode} mode should show '管理文件'"
        assert "重启内核" in items, f"{mode} mode should show '重启内核'"
        assert "停止会话" in items, f"{mode} mode should show '停止会话'"


if __name__ == "__main__":
    test_notebook_mode_excludes_terminal_actions()
    test_terminal_mode_excludes_notebook_actions()
    test_shared_actions_appear_in_both_modes()
    print("All FAB mode filtering tests passed!")
