"""Application-wide constants."""

APP_NAME = "Colab Shell"
APP_FULL_NAME = "Colab Shell: Notebook & TTY"
APP_VERSION = "2.2.1"
APP_BUILD_NUMBER = 14
UPDATE_CONFIG_URL = (
    "https://raw.githubusercontent.com/hhhhlkmlk94/Colab/zh-cn/version.json"
)
GITHUB_RELEASES_URL = "https://github.com/hhhhlkmlk94/Colab/releases/latest"
GITHUB_REPO_URL = "https://github.com/hhhhlkmlk94/Colab"

# ── Storage keys ──────────────────────────────────────────────────────────────
STORAGE_THEME = "colab_theme"
STORAGE_ONBOARDING_DONE = "colab_onboarding_done"
# NOTE: STORAGE_AUTH_METHOD ("colab_auth_method") was retired — the oauth2/adc
# dropdown was removed because flipping to ADC on a machine without
# Application Default Credentials bricked every backend call. Signed-in means
# OAuth2, always. The stored pref is left on-device (never deleted per
# policy) but no longer read; state.auth_method defaults to "oauth2".
STORAGE_DEFAULT_GPU = "colab_default_gpu"
STORAGE_DEFAULT_TPU = "colab_default_tpu"
STORAGE_DEFAULT_HIGH_MEM = "colab_default_high_mem"
STORAGE_DEFAULT_TIMEOUT = "colab_default_timeout"
STORAGE_DEFAULT_ENV = "colab_default_env"
# NOTE: STORAGE_KEEP_ALIVE ("colab_keep_alive") was retired in Phase 5 — the
# Active keep-alive toggle gated nothing after the ping loop was deleted in
# Phase 1. The stored pref is left on-device (never deleted per policy) but no
# longer read. STORAGE_KEEP_ALIVE_ON_DISCONNECT stays live (exit cleanup gate).
STORAGE_KEEP_ALIVE_ON_DISCONNECT = "colab_keep_alive_on_disconnect"
STORAGE_LOG_FORMAT = "colab_log_format"
STORAGE_DRIVE_MOUNT_PATH = "colab_drive_mount_path"
STORAGE_LOGTOSTDERR = "colab_logtostderr"
# Usage cache (account data, NOT local prefs): survives Clear Local Data by
# design — data_section.py deliberately omits these keys. TTL enforced in
# code (usage_cache.CACHE_TTL_SEC). Retired-key policy: removal means stop
# reading, never delete() on-device keys.
STORAGE_USAGE_CACHE = "colab_usage_cache"
STORAGE_USAGE_UPDATED_AT = "colab_usage_updated_at"

# ── Assistant (AI) settings ─────────────────────────────────────────────────
# Local prefs (survive Clear Local Data like the rest of this block). The
# router base URL points at an OpenAI-compatible endpoint; the bundled SKILL.md
# is injected into the system prompt — always, because there is no off switch.
STORAGE_AI_MODEL = "colab_ai_model"
# How hard the model thinks before answering. Both DDGS and lm-router expose
# this; "auto" sends nothing, so the router's own default applies.
STORAGE_AI_THINKING = "colab_ai_thinking"
THINKING_DEPTHS = ("auto", "minimal", "low", "medium", "high")
# The router URL is an ADVANCED OVERRIDE. When empty the app probes 8082..8092
# and embeds its own router, which is the normal path — see services/router.py.
STORAGE_AI_ROUTER_URL = "colab_ai_router_url"
AI_DEFAULT_ROUTER_URL = "http://127.0.0.1:8082/v1"
# How long a stop waits for the turn to notice its own flag before the UI
# hard-cancels it. A model that stopped emitting has stopped polling too, so
# the deadline is what keeps the Stop button from hanging forever.
TURN_STOP_GRACE_S = 5.0

# ── The model router ─────────────────────────────────────────────────────────
# The app owns its router: it probes for one already running before embedding
# its own, so a router the user started by hand is reused rather than shadowed
# (a second embed was a field bug in DDGS — ai_service.py:321). Values are
# DDGS's, which is the shipped configuration.
ENGINE_URL = "https://router.kiri.ng/run.py"
ROUTER_HOST = "127.0.0.1"
ROUTER_BASE_PORT = 8082
ROUTER_SPAN = 10  # probe 8082..8092 before embedding
ROUTER_PROBE_TIMEOUT = 0.5  # a closed port answers fast
ROUTER_HEALTH_TIMEOUT = 2.0  # a port we hold may be slow but alive
# A full-scan miss is remembered this long: the status watchdog ticks every
# few seconds and each miss would otherwise pay a serial 11-port scan of
# refused sockets.
PROBE_MISS_TTL = 30.0
# Cool-off after a router failure, so the UI stops claiming a loopback that
# just died is ready.
ROUTER_STICKY_COOLDOWN = 60.0
# The status loop that keeps the header pill and Settings honest. Foreground
# ticks are short because that is where a turning point is visible; a
# backgrounded window's state is re-read on resume via the wake event.
ROUTER_STATUS_INTERVAL_S = 3.0
ROUTER_STATUS_INTERVAL_BG_S = 30.0
# How long a "start the router" request may take before the UI says it failed.
# Embedding downloads the engine on a cold cache, which is the slow path.
ROUTER_START_TIMEOUT_S = 60.0
# router.kiri.ng answers 403 to default library user-agents, so the engine
# could never be fetched without this header.
ENGINE_USER_AGENT = f"ColabShell/{APP_VERSION}"

# One assistant step = one model call (a streamed reply, or one tool round).
# The Settings "what credits are for" copy is generated from these, never
# hand-typed, so it cannot drift from what is charged.
COST_STEP = 1
DAILY_FREE_CREDITS = 50
DAILY_PREMIUM_CREDITS = 500
STORAGE_CREDITS = "colab_credits"
STORAGE_LAST_RESET = "colab_last_reset"

# ── Kiri License (license.kiri.ng) ──────────────────────────────────────────
# The only checkout in this build: direct APK installs, Windows and Linux.
# The Worker owns payment policy; we hold a recovery ID and a signed
# entitlement token. A Play AAB is the "play" channel (free + ads, no premium)
# — see core/channel.py.
KIRI_LICENSE_BASE_URL = "https://license.kiri.ng"
# Matches LICENSE_PUBLIC_KEY in kiri-license/wrangler.toml. Public by design —
# it verifies tokens offline and can never sign anything.
KIRI_LICENSE_PUBLIC_KEY = (
    "MFkwEwYHKoZIzj0CAQYIKoZIzj0DAQcDQgAE-YfZ-yKdG3wYF1IR0XcpJH4RclAB"
    "nddMmAGXFI2J8sbC4gWY2POKc8hVrn0_uHxDZ9ufzwzg4buUimW-IEw4Uw"
)
# Stable app identifier sent to the Worker. The same value is used for
# checkout, restore and status — a temporary install id would orphan
# purchases on reinstall.
KIRI_LICENSE_APP_ID = "ng.kiri.collabshell"
KIRI_LICENSE_TIMEOUT = 15.0
SETTING_RECOVERY_ID = "kiri_recovery_id"
SETTING_TOKEN = "kiri_token"
SETTING_PRODUCT = "kiri_product"

# ── Hardware options (from colab_cli.client.Accelerator) ──────────────────────
# Free tier: CPU (always), T4 GPU (limited), TPU v5e1/v6e1 (limited)
# Paid: L4, G4, A100, H100
GPU_OPTIONS = ["T4", "L4", "G4", "A100", "H100"]
TPU_OPTIONS = ["v5e1", "v6e1"]
HARDWARE_TYPES = ["CPU", "GPU", "TPU"]

# Free-tier indicators — show contextual tips to users
FREE_TIER_GPU = ["T4"]
FREE_TIER_TPU = ["v5e1", "v6e1"]
PAID_TIER_GPU = ["L4", "G4", "A100", "H100"]
# Accelerators offering a single machine shape: High-RAM is ignored for these
# (matches upstream colab_cli.client.HIGH_MEM_ONLY_ACCELERATORS).
SINGLE_SHAPE_ACCELERATORS = ["L4", "V5E1", "V6E1"]

# ── Timeout presets ───────────────────────────────────────────────────────────
TIMEOUT_OPTIONS = [10, 30, 60, 120, 300, 600]
DEFAULT_TIMEOUT = 30

# ── Log export formats (from colab_cli.converter) ─────────────────────────────
LOG_FORMATS = ["ipynb", "md", "jsonl", "txt"]

# ── Auth methods (from colab_cli.auth.AuthProvider) ───────────────────────────
AUTH_METHODS = ["oauth2", "adc"]

# ── Labels ────────────────────────────────────────────────────────────────────
LBL_HOME = "首页"
LBL_HISTORY = "历史"
LBL_SETTINGS = "设置"
LBL_NOTEBOOKS = "笔记本"
LBL_TERMINAL = "终端"
LBL_NEW_SESSION = "新建会话"
LBL_NEW_NOTEBOOK = "新建笔记本"
LBL_NEW_TERMINAL = "新建终端"
LBL_QUICK_RUN = "快速运行"
LBL_FILES = "文件"
LBL_CLOUD_FILES = "云端文件"
LBL_SESSIONS = "会话"
LBL_ACTIVE_SESSIONS = "运行中的会话"
LBL_EXECUTE = "运行"
LBL_STOP = "停止"
LBL_RESTART = "重启内核"
LBL_UPLOAD = "上传"
LBL_DOWNLOAD = "下载"
LBL_INSTALL = "安装依赖"
LBL_MOUNT_DRIVE = "挂载云盘"
LBL_AUTH_GCP = "GCP 认证"
LBL_OPEN_BROWSER = "网页版 Colab"
LBL_EXPORT_LOG = "导出日志"
LBL_MANAGE_COMPUTE = "管理计算资源"
LBL_SIGN_IN = "登录 Google"
LBL_RE_AUTH = "重新认证"

# ── Error messages ────────────────────────────────────────────────────────────
ERR_NETWORK = "网络错误，请检查您的网络连接。"
ERR_GENERIC = "出现错误，请重试。"
ERR_NO_SESSION = "暂无运行中的会话，请先创建一个。"
ERR_SESSION_LOST = "会话似乎已断开，可能已超时。"
ERR_AUTH_EXPIRED = "认证已过期，请重新登录。"
ERR_CLI_NOT_FOUND = "未安装 Google Colab CLI 或无法访问。"

# ── Help / tips (contextual guidance for non-developers) ──────────────────────
TIP_CPU = "CPU 会话永久免费且随时可用，适合轻量任务。"
TIP_GPU_FREE = "免费版提供 T4 GPU，存在使用额度限制。"
TIP_GPU_PAID = "此 GPU 需要 Colab Pro 或按量付费。"
TIP_TPU_FREE = "免费版提供 TPU，存在使用额度限制。"
TIP_SESSION_NAME = "可选，留空将自动生成随机名称。"
TIP_HIGH_RAM = (
    "高内存配置需要 Colab Pro 或 Pro+ 订阅。"
    "L4 与 TPU 仅提供单一规格，将忽略此项。"
)
TIP_TIMEOUT = "等待代码执行完成的最长超时时间。"
TIP_DRIVE_MOUNT = "挂载您的 Google 云端硬盘以便在 Colab 中访问文件。"
TIP_AUTH_OAUTH2 = "通过浏览器登录认证，推荐大多数用户使用。"
