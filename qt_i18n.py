# Copyright: AkihaZhang
# Lightweight localization hooks for hardcoded fork strings in aqt (Python/Qt) and SvelteKit WebViews.

from __future__ import annotations

import logging
import re
import sys
import weakref
from collections.abc import Callable, Sequence
from typing import Any

from . import dom_i18n

logger = logging.getLogger("anki_rwkv_zh_cn")

_PROGRESS_TITLES: dict[str, str] = {
    "RWKV State Cache": "RWKV 状态缓存",
    "Calibration Data": "校准数据",
    "RWKV Reschedule": "RWKV 重新排程",
}

_PROGRESS_LABELS: dict[str, str] = {
    "Loading RWKV state cache...": "正在加载 RWKV 状态缓存...",
    "Updating RWKV state after sync...": "同步后正在更新 RWKV 状态...",
    "Preparing RWKV reschedule...": "正在准备 RWKV 重新排程...",
    "Building RWKV state cache": "正在构建 RWKV 状态缓存",
    "Loading RWKV cache deltas": "正在加载 RWKV 缓存增量",
    "Updating RWKV state cache": "正在更新 RWKV 状态缓存",
    "Recomputing RWKV calibration data": "正在重新计算 RWKV 校准数据",
    "Replaying RWKV history with missing first-review elapsed time": "正在重放缺少首次复习耗时信息的 RWKV 历史记录",
}

_TOOLTIP_EXACT: dict[str, str] = {
    "Calibration data preparation failed.": "校准数据准备失败。",
    "Calibration data prepared.": "校准数据已准备就绪。",
    "Calibration data could not be prepared.": "无法准备校准数据。",
    "RWKV reschedule failed.": "RWKV 重新排程失败。",
    "RWKV reschedule could not be started.": "无法启动 RWKV 重新排程。",
    "RWKV review state recovered.": "RWKV 复习状态已恢复。",
    "RWKV state cache ready.": "RWKV 状态缓存已就绪。",
    "RWKV state recovery failed.": "RWKV 状态恢复失败。",
    "RWKV state cache could not be built.": "无法构建 RWKV 状态缓存。",
    "RWKV state cache build failed.": "RWKV 状态缓存构建失败。",
}

_TOOLTIP_PATTERNS: list[tuple[re.Pattern[str], str]] = [
    (
        re.compile(r"^RWKV rescheduled (\d+) cards\.$"),
        r"RWKV 已重新排程 \1 张卡片。",
    ),
    (
        re.compile(r"^Cleared outdated FSRS-7 parameters from (\d+) preset\(s\)\.$"),
        r"已从 \1 个预设中清除旧版 FSRS-7 参数。",
    ),
]

_FILTERED_DECK_TITLE = "RWKV State"
_FILTERED_DECK_TITLE_ZH = "RWKV 状态"
_FILTERED_DECK_TEXT_MAP: dict[str, str] = {
    (
        "This filtered deck is sorted by retrievability, but the RWKV state "
        "is not ready. Building it replays your whole review history and "
        "can take several minutes.\n\n"
        "Build the RWKV state first (with progress) and then the deck, or "
        "build the deck now in FSRS retrievability order."
    ): (
        "此筛选牌组按记忆可保留性排序，但 RWKV 状态尚未就绪。"
        "构建状态需要重放你的全部复习历史，可能需要几分钟时间。\n\n"
        "你可以先构建 RWKV 状态（显示进度）再构建牌组，或立即按 FSRS 记忆可保留性顺序构建牌组。"
    ),
    (
        "This filtered deck's search uses RWKV values, so the RWKV state "
        "is needed to choose its cards, but it is not ready. Building it "
        "replays your whole review history and can take several minutes.\n\n"
        "Build the RWKV state first (with progress) and then the deck?"
    ): (
        "此筛选牌组的搜索条件使用了 RWKV 数值，需要 RWKV 状态来筛选卡片，但状态尚未就绪。"
        "构建状态需要重放你的全部复习历史，可能需要几分钟时间。\n\n"
        "是否先构建 RWKV 状态（显示进度）再构建牌组？"
    ),
}
_FILTERED_DECK_BUTTON_MAP: dict[str, str] = {
    "Build RWKV State": "构建 RWKV 状态",
    "Build Deck Now in FSRS Order": "立即按 FSRS 顺序构建牌组",
}


def translate_progress_title(title: str) -> str:
    return _PROGRESS_TITLES.get(title, title)


def translate_progress_label(label: str) -> str:
    return _PROGRESS_LABELS.get(label, label)


def translate_tooltip_msg(msg: str) -> str:
    if msg in _TOOLTIP_EXACT:
        return _TOOLTIP_EXACT[msg]
    for pattern, repl in _TOOLTIP_PATTERNS:
        if pattern.match(msg):
            return pattern.sub(repl, msg)
    return msg


def translate_filtered_deck_dialog(
    text: str, title: str, buttons: Sequence[Any] | None
) -> tuple[str, str, Sequence[Any] | None]:
    if title != _FILTERED_DECK_TITLE:
        return text, title, buttons
    new_text = _FILTERED_DECK_TEXT_MAP.get(text, text)
    new_buttons: Sequence[Any] | None = buttons
    if buttons is not None:
        mapped = []
        for btn in buttons:
            if isinstance(btn, str) and btn in _FILTERED_DECK_BUTTON_MAP:
                mapped.append(_FILTERED_DECK_BUTTON_MAP[btn])
            else:
                mapped.append(btn)
        new_buttons = mapped
    return new_text, _FILTERED_DECK_TITLE_ZH, new_buttons


def _is_zh_cn_safe(is_zh_cn: Callable[[str], bool]) -> bool:
    try:
        import anki.lang

        return is_zh_cn(anki.lang.current_lang)
    except Exception:
        logger.debug("Unable to read current Anki language", exc_info=True)
        return False


def _install_webview_dom_hook(is_zh_cn: Callable[[str], bool]) -> None:
    from aqt.qt import qconnect
    from aqt.webview import AnkiWebView

    if getattr(AnkiWebView.load_sveltekit_page, "_anki_rwkv_zh_cn_patched", False):
        return
    orig_load = AnkiWebView.load_sveltekit_page

    def patched_load_sveltekit_page(
        self: Any, path: str, cache_bust: bool = False
    ) -> Any:
        route = dom_i18n.match_route(path)
        self._anki_rwkv_zh_cn_route = route
        if route is not None and not getattr(
            self, "_anki_rwkv_zh_cn_connected", False
        ):
            wv_ref = weakref.ref(self)

            def on_load_finished(ok: bool) -> None:
                try:
                    if not ok or not _is_zh_cn_safe(is_zh_cn):
                        return
                    wv = wv_ref()
                    if wv is None:
                        return
                    active_route = getattr(wv, "_anki_rwkv_zh_cn_route", None)
                    if not active_route:
                        return
                    script = dom_i18n.build_dom_i18n_script(active_route)
                    if script:
                        wv.eval(script)
                except Exception:
                    logger.exception("WebView DOM localization failed")

            qconnect(self.loadFinished, on_load_finished)
            self._anki_rwkv_zh_cn_connected = True
        return orig_load(self, path, cache_bust=cache_bust)

    patched_load_sveltekit_page._anki_rwkv_zh_cn_patched = True  # type: ignore[attr-defined]
    AnkiWebView.load_sveltekit_page = patched_load_sveltekit_page  # type: ignore[method-assign]


def _install_progress_hook(is_zh_cn: Callable[[str], bool]) -> None:
    from aqt.progress import ProgressManager

    if not getattr(ProgressManager.start, "_anki_rwkv_zh_cn_patched", False):
        orig_start = ProgressManager.start

        def patched_start(
            self: Any,
            max: int = 0,
            min: int = 0,
            label: str | None = None,
            parent: Any = None,
            immediate: bool = False,
            title: str = "Anki",
        ) -> Any:
            try:
                if _is_zh_cn_safe(is_zh_cn):
                    if isinstance(label, str):
                        label = translate_progress_label(label)
                    if isinstance(title, str):
                        title = translate_progress_title(title)
            except Exception:
                logger.exception("ProgressManager.start translation hook failed")
            return orig_start(
                self,
                max=max,
                min=min,
                label=label,
                parent=parent,
                immediate=immediate,
                title=title,
            )

        patched_start._anki_rwkv_zh_cn_patched = True  # type: ignore[attr-defined]
        ProgressManager.start = patched_start  # type: ignore[method-assign]

    if not getattr(ProgressManager.update, "_anki_rwkv_zh_cn_patched", False):
        orig_update = ProgressManager.update

        def patched_update(
            self: Any,
            label: str | None = None,
            value: int | None = None,
            process: bool = True,
            maybeShow: bool = True,
            max: int | None = None,
            details: str | None = None,
            bars: Any = None,
        ) -> Any:
            try:
                if _is_zh_cn_safe(is_zh_cn) and isinstance(label, str):
                    label = translate_progress_label(label)
            except Exception:
                logger.exception("ProgressManager.update translation hook failed")
            return orig_update(
                self,
                label=label,
                value=value,
                process=process,
                maybeShow=maybeShow,
                max=max,
                details=details,
                bars=bars,
            )

        patched_update._anki_rwkv_zh_cn_patched = True  # type: ignore[attr-defined]
        ProgressManager.update = patched_update  # type: ignore[method-assign]


def _install_dynamic_dr_plot_dialog_hook(is_zh_cn: Callable[[str], bool]) -> None:
    try:
        from aqt.dynamic_desired_retention_plot import (
            DynamicDesiredRetentionPlotDialog,
        )
    except ImportError:
        return

    if getattr(
        DynamicDesiredRetentionPlotDialog.__init__,
        "_anki_rwkv_zh_cn_patched",
        False,
    ):
        return
    orig_init = DynamicDesiredRetentionPlotDialog.__init__

    def patched_init(self: Any, *args: Any, **kwargs: Any) -> None:
        orig_init(self, *args, **kwargs)
        try:
            if _is_zh_cn_safe(is_zh_cn) and self.windowTitle() == "Dynamic DR Plot":
                self.setWindowTitle("动态期望保留率图表")
        except Exception:
            logger.exception("DynamicDesiredRetentionPlotDialog title hook failed")

    patched_init._anki_rwkv_zh_cn_patched = True  # type: ignore[attr-defined]
    DynamicDesiredRetentionPlotDialog.__init__ = patched_init  # type: ignore[method-assign]


def _replace_imported_refs(orig_obj: Any, new_obj: Any, attr_name: str) -> None:
    for mod_name, mod in list(sys.modules.items()):
        if mod is None or not (
            mod_name == "aqt.rwkv_filtered_deck"
            or mod_name.startswith("aqt.rwkv.")
            or mod_name == "aqt.rwkv_scheduler"
        ):
            continue
        if getattr(mod, attr_name, None) is orig_obj:
            try:
                setattr(mod, attr_name, new_obj)
            except Exception:
                logger.exception(
                    "Failed to update %s.%s reference", mod_name, attr_name
                )


def _install_tooltip_hook(is_zh_cn: Callable[[str], bool]) -> None:
    import aqt.utils

    orig_tooltip = aqt.utils.tooltip
    if getattr(orig_tooltip, "_anki_rwkv_zh_cn_patched", False):
        return

    def patched_tooltip(
        msg: str,
        period: int = 3000,
        parent: Any = None,
        x_offset: int = 0,
        y_offset: int = 100,
    ) -> Any:
        try:
            if _is_zh_cn_safe(is_zh_cn) and isinstance(msg, str):
                msg = translate_tooltip_msg(msg)
        except Exception:
            logger.exception("Tooltip translation hook failed")
        return orig_tooltip(
            msg,
            period=period,
            parent=parent,
            x_offset=x_offset,
            y_offset=y_offset,
        )

    patched_tooltip._anki_rwkv_zh_cn_patched = True  # type: ignore[attr-defined]
    aqt.utils.tooltip = patched_tooltip
    _replace_imported_refs(orig_tooltip, patched_tooltip, "tooltip")


def _install_filtered_deck_dialog_hook(is_zh_cn: Callable[[str], bool]) -> None:
    import aqt.utils

    orig_ask = aqt.utils.ask_user_dialog
    if getattr(orig_ask, "_anki_rwkv_zh_cn_patched", False):
        return

    def patched_ask_user_dialog(
        text: str,
        callback: Callable[[int], None],
        buttons: Sequence[Any] | None = None,
        default_button: int = 1,
        parent: Any = None,
        title: str = "Anki",
        **kwargs: Any,
    ) -> Any:
        try:
            if _is_zh_cn_safe(is_zh_cn) and title == _FILTERED_DECK_TITLE:
                text, title, buttons = translate_filtered_deck_dialog(
                    text, title, buttons
                )
        except Exception:
            logger.exception("Filtered deck ask_user_dialog hook failed")
        return orig_ask(
            text,
            callback=callback,
            buttons=buttons,
            default_button=default_button,
            parent=parent,
            title=title,
            **kwargs,
        )

    patched_ask_user_dialog._anki_rwkv_zh_cn_patched = True  # type: ignore[attr-defined]
    aqt.utils.ask_user_dialog = patched_ask_user_dialog
    try:
        import aqt.rwkv_filtered_deck as rfd

        if getattr(rfd, "ask_user_dialog", None) is orig_ask:
            rfd.ask_user_dialog = patched_ask_user_dialog
    except ImportError:
        pass
    except Exception:
        logger.exception("Failed to patch aqt.rwkv_filtered_deck.ask_user_dialog")


def install_hooks(is_zh_cn: Callable[[str], bool]) -> None:
    for installer in (
        _install_webview_dom_hook,
        _install_progress_hook,
        _install_dynamic_dr_plot_dialog_hook,
        _install_tooltip_hook,
        _install_filtered_deck_dialog_hook,
    ):
        try:
            installer(is_zh_cn)
        except Exception:
            logger.exception("Failed to install hook %s", installer.__name__)
