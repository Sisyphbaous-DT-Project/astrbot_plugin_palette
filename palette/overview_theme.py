"""AstrBot 4.30 总览页与首次引导页的表面样式。"""

from __future__ import annotations

from .glass import backdrop_filter_lines, build_glass_tokens

_MAIN = "html.astrbot-palette-active #app .v-main"


def build_overview_theme_css(stats_card_blur: int) -> str:
    blur = max(0, min(40, stats_card_blur))
    tokens = build_glass_tokens(blur)
    carriers = [
        f"{_MAIN} .overview-panel",
        f"{_MAIN} .system-status-bar",
    ]
    return "\n".join(
        [
            ",\n".join(carriers) + " {",
            f"  background: {tokens.surface} !important;",
            f"  background-color: {tokens.surface} !important;",
            f"  border-color: {tokens.border} !important;",
            f"  box-shadow: {tokens.shadow} !important;",
            *backdrop_filter_lines(blur),
            "}",
            "",
            "html.astrbot-palette-active #app .setup-page-container {",
            "  background: transparent !important;",
            "  background-color: transparent !important;",
            "}",
        ]
    )
