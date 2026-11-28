"""HomeScreen — session list, quick actions, offline banner, and feature overview."""

import logging

import flet as ft

from components.brand_header import build_brand_header
from components.new_session_sheet import show_new_session_sheet
from components.session_card import build_session_card
from core import constants, tokens
from core.styles import glass_card
from core.theme import AppColors, adaptive_glass_bg
from screens.home.cards import action_button, feature_card, step_row
from services.colab.session_ops import SessionListError
from state import AppStateCtx, ControllerMethodsCtx, ServiceCtx

logger = logging.getLogger("HomeScreen")


@ft.component
def HomeScreen() -> ft.Control:
    """Landing dashboard — active sessions, quick action launch, features and guide."""
    state = ft.use_context(AppStateCtx)
    services = ft.use_context(ServiceCtx)
    controller = ft.use_context(ControllerMethodsCtx)
    page = ft.context.page

    sessions, set_sessions = ft.use_state([])
    is_loading, set_loading = ft.use_state(False)
    sessions_error, set_sessions_error = ft.use_state("")

    async def _load_sessions():
        set_loading(True)
        try:
            data = await services.colab.list_sessions(auth_method=state.auth_method)
            set_sessions_error("")
            state.active_sessions = data or []
            set_sessions(list(state.active_sessions))
        except SessionListError as ex:
            logger.warning("Could not verify active sessions: %s", ex)
            state.active_sessions = []
            set_sessions([])
            set_sessions_error(
                "无法验证 Colab 会话状态，在 Colab 确认可用前不会显示已保存的运行时。"
            )
        except Exception:
            logger.exception("Failed to load active sessions")
            set_sessions_error("无法加载 Colab 会话列表，请重试。")
        finally:
            set_loading(False)

    ft.use_effect(
        lambda: (
            page.run_task(_load_sessions)
            if state.is_online and state.is_authenticated
            else None
        ),
        [
            state.is_online,
            state.is_authenticated,
            # Re-fetch when the dashboard becomes visible again: closing the
            # assistant (or any subview) does not remount this screen, so
            # without these deps the session list stayed stale.
            state.assistant_open,
            state.active_subview,
            state.current_tab,
        ],
    )

    def _on_session_tap(session: dict):
        controller.open_session(session.get("name", ""), "notebook")

    def _on_new_session(mode: str):
        show_new_session_sheet(
            page=page,
            state=state,
            colab_service=services.colab,
            ad_service=None,
            on_session_created=lambda name: controller.open_session(name, mode),
            snack_func=controller.show_snack,
            mode=mode,
            ignore_warning=False,
            storage=services.storage,
        )

    # ── Offline banner ────────────────────────────────────────────────────────
    offline_banner = ft.Container(
        content=ft.Row(
            controls=[
                ft.Icon(
                    ft.Icons.WIFI_OFF_ROUNDED,
                    color=ft.Colors.ON_ERROR_CONTAINER,
                    size=tokens.ICON_SM,
                ),
                ft.Text(
                    "当前处于离线状态，部分功能可能不可用。",
                    size=tokens.FONT_XS,
                    color=ft.Colors.ON_ERROR_CONTAINER,
                    expand=True,
                ),
            ],
            spacing=tokens.SPACE_SM,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        padding=ft.Padding(
            tokens.SPACE_LG, tokens.SPACE_SM, tokens.SPACE_LG, tokens.SPACE_SM
        ),
        bgcolor=ft.Colors.ERROR_CONTAINER,
        visible=not state.is_online,
    )

    # ── Auth status chip ──────────────────────────────────────────────────────
    auth_status_chip = ft.Container(
        content=ft.Row(
            controls=[
                ft.Icon(
                    ft.Icons.CHECK_CIRCLE_ROUNDED
                    if state.is_authenticated
                    else ft.Icons.WARNING_ROUNDED,
                    size=tokens.ICON_SM,
                    color=AppColors.SUCCESS
                    if state.is_authenticated
                    else AppColors.WARNING,
                ),
                ft.Text(
                    f"已登录: {state.auth_email}"
                    if state.is_authenticated
                    else "未登录",
                    size=tokens.FONT_XS,
                    color=ft.Colors.ON_SURFACE_VARIANT,
                ),
            ],
            spacing=tokens.SPACE_SM,
            alignment=ft.MainAxisAlignment.START,
        ),
        padding=ft.Padding(
            tokens.SPACE_MD,
            tokens.SPACE_SM,
            tokens.SPACE_MD,
            tokens.SPACE_SM,
        ),
        border_radius=tokens.RADIUS_PILL,
        bgcolor=adaptive_glass_bg(),
        margin=ft.Margin(tokens.SPACE_LG, 0, tokens.SPACE_LG, tokens.SPACE_SM),
    )

    # ── Sessions list content ─────────────────────────────────────────────────
    if is_loading:
        sessions_content: ft.Control = ft.Container(
            content=ft.ProgressRing(width=tokens.SPINNER_LG, height=tokens.SPINNER_LG),
            alignment=ft.Alignment.CENTER,
            padding=tokens.SPACE_XXL,
        )
    elif not sessions:
        sessions_content = ft.Container(
            content=ft.Column(
                controls=[
                    ft.Icon(
                        ft.Icons.STORAGE_ROUNDED,
                        size=tokens.ICON_XXL,
                        color=ft.Colors.ON_SURFACE_VARIANT,
                    ),
                    ft.Text(
                        "无法验证会话状态"
                        if sessions_error
                        else "暂无运行中的会话",
                        size=tokens.FONT_MD,
                        color=ft.Colors.ON_SURFACE_VARIANT,
                        weight=ft.FontWeight.W_500,
                    ),
                    ft.Text(
                        sessions_error
                        or "点击新建笔记本、终端或文件即可开始。",
                        size=tokens.FONT_XS,
                        color=ft.Colors.ON_SURFACE_VARIANT,
                        text_align=ft.TextAlign.CENTER,
                    ),
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=tokens.SPACE_SM,
            ),
            alignment=ft.Alignment.CENTER,
            padding=tokens.SPACE_XXL,
        )
    else:
        sessions_content = ft.Column(
            controls=[
                build_session_card(
                    session=s, on_click=lambda e, s=s: _on_session_tap(s)
                )
                for s in sessions
            ],
            spacing=0,
        )

    # ── Features section ──────────────────────────────────────────────────────
    features_section = ft.Container(
        content=ft.Column(
            controls=[
                ft.Text(
                    "ColabShell 功能概览",
                    size=tokens.FONT_MD,
                    weight=ft.FontWeight.W_600,
                ),
                ft.Container(height=tokens.SPACE_SM),
                feature_card(
                    ft.Icons.MENU_BOOK_ROUNDED,
                    "交互式 Jupyter 笔记本",
                    "打开并运行 .ipynb 笔记本，逐单元执行代码并查看富文本与输出。",
                    AppColors.BADGE_GPU,
                ),
                feature_card(
                    ft.Icons.TERMINAL_ROUNDED,
                    "完整交互式终端",
                    "实时接入云端运行时的 bash shell，支持标准输入输出流。",
                    AppColors.BADGE_TPU,
                ),
                feature_card(
                    ft.Icons.MEMORY_ROUNDED,
                    "免费硬件加速器",
                    "利用 Google Colab 免费 CPU、T4 GPU 与 TPU v5e1/v6e1 进行计算任务。",
                    ft.Colors.PRIMARY,
                ),
                feature_card(
                    ft.Icons.FOLDER_SPECIAL_ROUNDED,
                    "云端文件管理器",
                    "浏览、上传、下载并管理 Colab 容器中的远程工作区文件。",
                    AppColors.SUCCESS,
                ),
            ],
            spacing=tokens.SPACE_MD,
        ),
        padding=ft.Padding(
            left=tokens.SPACE_LG,
            right=tokens.SPACE_LG,
            top=tokens.SPACE_LG,
            bottom=tokens.SPACE_SM,
        ),
    )

    # ── How It Works section ──────────────────────────────────────────────────
    how_it_works = ft.Container(
        content=ft.Column(
            controls=[
                ft.Text(
                    "使用流程",
                    size=tokens.FONT_MD,
                    weight=ft.FontWeight.W_600,
                ),
                ft.Container(height=tokens.SPACE_SM),
                step_row(
                    "1",
                    "登录账号",
                    "使用您的 Google 账号安全授权登录",
                ),
                step_row(
                    "2",
                    "创建会话",
                    "启动云端工作区会话并选择所需硬件",
                ),
                step_row(
                    "3",
                    "开始编写",
                    "通过底部导航切换至笔记本或终端",
                ),
            ],
            spacing=tokens.SPACE_MD,
        ),
        padding=ft.Padding(
            left=tokens.SPACE_LG,
            right=tokens.SPACE_LG,
            top=tokens.SPACE_LG,
            bottom=tokens.SPACE_SM,
        ),
    )

    return ft.Column(
        controls=[
            build_brand_header(),
            offline_banner,
            auth_status_chip,
            # Quick actions
            ft.Container(
                content=ft.Column(
                    controls=[
                        glass_card(
                            ft.Row(
                                controls=[
                                    action_button(
                                        ft.Icons.EDIT_NOTE_ROUNDED,
                                        constants.LBL_NEW_NOTEBOOK,
                                        lambda e: _on_new_session("notebook"),
                                    ),
                                    action_button(
                                        ft.Icons.TERMINAL_ROUNDED,
                                        constants.LBL_NEW_TERMINAL,
                                        lambda e: _on_new_session("terminal"),
                                    ),
                                    action_button(
                                        ft.Icons.FOLDER_ROUNDED,
                                        constants.LBL_FILES,
                                        lambda e: _on_new_session("files"),
                                    ),
                                ],
                                alignment=ft.MainAxisAlignment.SPACE_AROUND,
                            ),
                            margin=ft.Margin(
                                tokens.SPACE_LG,
                                tokens.SPACE_XS,
                                tokens.SPACE_LG,
                                tokens.SPACE_XS,
                            ),
                        ),
                    ],
                ),
                padding=ft.Padding(0, tokens.SPACE_SM, 0, 0),
            ),
            # Sessions header & list
            ft.Container(
                content=ft.Row(
                    controls=[
                        ft.Text(
                            constants.LBL_ACTIVE_SESSIONS,
                            size=tokens.FONT_SM,
                            weight=ft.FontWeight.W_700,
                            color=ft.Colors.PRIMARY,
                            style=ft.TextStyle(letter_spacing=1),
                        ),
                        ft.IconButton(
                            icon=ft.Icons.REFRESH_ROUNDED,
                            icon_size=tokens.ICON_SM,
                            tooltip="刷新",
                            on_click=lambda e: page.run_task(_load_sessions),
                        ),
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                ),
                padding=ft.Padding(
                    tokens.SPACE_LG, tokens.SPACE_MD, tokens.SPACE_LG, tokens.SPACE_XS
                ),
            ),
            ft.Container(
                content=sessions_content,
                padding=ft.Padding(
                    tokens.SPACE_LG, 0, tokens.SPACE_LG, tokens.SPACE_LG
                ),
            ),
            features_section,
            how_it_works,
            ft.Container(height=tokens.ICON_XXXL),
        ],
        spacing=0,
        scroll=ft.ScrollMode.AUTO,
        expand=True,
    )
