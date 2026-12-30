# Copyright: AkihaZhang
# Local Simplified Chinese (zh-CN) localization add-on for JSchoreels/anki (FSRS-7 / RWKV fork).

from __future__ import annotations

import json
import logging
from pathlib import Path
from typing import Any

from .ftl_eval import FtlCatalog

logger = logging.getLogger("anki_rwkv_zh_cn")

_ADDON_DIR = Path(__file__).resolve().parent
_FTL_ROOT = _ADDON_DIR / "ftl"

_CATALOG = FtlCatalog()
_FTL_BY_MODULE: dict[str, list[str]] = {}
_INDEX_TO_KEY: dict[tuple[int, int], str] | None = None
_KEY_TO_INDEX: dict[str, tuple[int, int]] | None = None


def _load_ftls() -> None:
    for subdir in ("core", "qt", "compat"):
        folder = _FTL_ROOT / subdir
        if not folder.is_dir():
            continue
        for path in sorted(folder.glob("*.ftl")):
            text = path.read_text(encoding="utf-8")
            if not text.strip():
                continue
            if not text.endswith("\n"):
                text += "\n"
            _CATALOG.add_ftl(text)
            mod_name = path.stem.replace("-", "_")
            _FTL_BY_MODULE.setdefault(mod_name, []).append(text)


def _ensure_index_maps() -> tuple[dict[tuple[int, int], str], dict[str, tuple[int, int]]]:
    global _INDEX_TO_KEY, _KEY_TO_INDEX
    if _INDEX_TO_KEY is not None and _KEY_TO_INDEX is not None:
        return _INDEX_TO_KEY, _KEY_TO_INDEX

    import anki._fluent

    idx_to_key: dict[tuple[int, int], str] = {}
    key_to_idx: dict[str, tuple[int, int]] = {}
    enum_cls = anki._fluent.LegacyTranslationEnum
    for name, value in vars(enum_cls).items():
        if name.startswith("_") or not isinstance(value, tuple) or len(value) != 2:
            continue
        key = name.lower().replace("_", "-")
        idx_to_key[value] = key
        key_to_idx[key] = value
    _INDEX_TO_KEY = idx_to_key
    _KEY_TO_INDEX = key_to_idx
    return idx_to_key, key_to_idx


def _is_zh_cn_lang(lang: str) -> bool:
    norm = lang.replace("_", "-").lower()
    return norm in ("zh", "zh-cn", "zh-hans", "zh-hans-cn")


def _inject_i18n_json(modules: list[str], raw_json: bytes) -> bytes:
    data = json.loads(raw_json.decode("utf-8"))
    langs = data.get("langs")
    resources = data.get("resources")
    if not isinstance(langs, list) or not isinstance(resources, list):
        return raw_json
    zh_indices = [
        idx
        for idx, lang in enumerate(langs)
        if isinstance(lang, str) and _is_zh_cn_lang(lang)
    ]
    if not zh_indices:
        return raw_json

    extra_chunks: list[str] = []
    if not modules:
        # Empty modules list means "provide all modules" (used by setupGlobalI18n()).
        for chunks in _FTL_BY_MODULE.values():
            extra_chunks.extend(chunks)
    else:
        seen_mods: set[str] = set()
        for mod in modules:
            norm_mod = mod.replace("-", "_")
            if norm_mod in seen_mods:
                continue
            seen_mods.add(norm_mod)
            if chunks := _FTL_BY_MODULE.get(norm_mod):
                extra_chunks.extend(chunks)
    if not extra_chunks:
        return raw_json

    patch_text = "\n\n" + "\n".join(extra_chunks)
    zh_idx = zh_indices[0]
    if 0 <= zh_idx < len(resources) and isinstance(resources[zh_idx], str):
        resources[zh_idx] = resources[zh_idx] + patch_text
        return json.dumps(data, ensure_ascii=False).encode("utf-8")
    return raw_json


def _install_python_hook() -> None:
    import anki._backend
    import anki.lang

    tr_cls = anki._backend.Translations
    if getattr(tr_cls._translate, "_anki_rwkv_zh_cn_patched", False):
        return
    orig_translate = tr_cls._translate

    def patched_translate(
        self: Any, module: int, message: int, args: dict[str, Any]
    ) -> str:
        try:
            if _is_zh_cn_lang(anki.lang.current_lang):
                idx_to_key, key_to_idx = _ensure_index_maps()
                key = idx_to_key.get((module, message))
                if key is not None and key in _CATALOG:

                    def fallback_msg(ref_key: str) -> str | None:
                        ref_idx = key_to_idx.get(ref_key)
                        if ref_idx is None:
                            return None
                        return orig_translate(self, ref_idx[0], ref_idx[1], {})

                    formatted = _CATALOG.format(key, args, fallback_msg=fallback_msg)
                    if formatted is not None:
                        return formatted
        except Exception:
            logger.exception("Python translation hook failed")
        return orig_translate(self, module, message, args)

    patched_translate._anki_rwkv_zh_cn_patched = True  # type: ignore[attr-defined]
    tr_cls._translate = patched_translate  # type: ignore[method-assign]


def _install_webview_hook() -> None:
    import anki._backend
    from anki import generic_pb2, i18n_pb2

    backend_cls = anki._backend.RustBackend
    if hasattr(backend_cls, "i18n_resources_raw") and not getattr(
        backend_cls.i18n_resources_raw, "_anki_rwkv_zh_cn_patched", False
    ):
        orig_raw = backend_cls.i18n_resources_raw

        def patched_raw(self: Any, input: bytes) -> bytes:
            raw_out = orig_raw(self, input)
            try:
                req = i18n_pb2.I18nResourcesRequest.FromString(input)
                modules = list(req.modules)
                out = generic_pb2.Json.FromString(raw_out)
                new_json = _inject_i18n_json(modules, out.json)
                if new_json is not out.json:
                    out.json = new_json
                    return out.SerializeToString()
            except Exception:
                logger.exception("WebView i18n_resources_raw hook failed")
            return raw_out

        patched_raw._anki_rwkv_zh_cn_patched = True  # type: ignore[attr-defined]
        backend_cls.i18n_resources_raw = patched_raw  # type: ignore[method-assign]

    if hasattr(backend_cls, "i18n_resources") and not getattr(
        backend_cls.i18n_resources, "_anki_rwkv_zh_cn_patched", False
    ):
        orig_fn = backend_cls.i18n_resources

        def patched_fn(self: Any, *args: Any, **kwargs: Any) -> Any:
            raw_json = orig_fn(self, *args, **kwargs)
            try:
                modules = list(kwargs.get("modules") or (args[0] if args else ()))
                if isinstance(raw_json, (bytes, bytearray)):
                    return _inject_i18n_json(modules, bytes(raw_json))
            except Exception:
                logger.exception("WebView i18n_resources hook failed")
            return raw_json

        patched_fn._anki_rwkv_zh_cn_patched = True  # type: ignore[attr-defined]
        backend_cls.i18n_resources = patched_fn  # type: ignore[method-assign]


def _refresh_menus() -> None:
    try:
        import anki.lang
        import aqt
        from aqt.utils import tr

        mw = aqt.mw
        if mw is None or not _is_zh_cn_lang(anki.lang.current_lang):
            return
        form = getattr(mw, "form", None)
        if form is None:
            return
        menu = getattr(form, "menuCampaign", None)
        if menu is not None:
            menu.setTitle(tr.qt_misc_campaign_menu())
            for action in menu.actions():
                if action is getattr(form, "actionCampaignUpload", None):
                    action.setText(tr.qt_misc_campaign_upload())
                elif action is getattr(form, "actionCampaignDetails", None):
                    action.setText(tr.qt_misc_campaign_details())
                elif action is getattr(form, "actionStopMonthlyUploads", None):
                    action.setText(tr.qt_misc_campaign_stop_monthly())
                elif action.text() == "Sharing preferences":
                    action.setText(tr.qt_misc_campaign_preferences())
    except Exception:
        logger.exception("Menu refresh failed")


def _init() -> None:
    from . import qt_i18n

    _load_ftls()
    _install_python_hook()
    _install_webview_hook()
    qt_i18n.install_hooks(_is_zh_cn_lang)
    _refresh_menus()
    try:
        from aqt import gui_hooks

        gui_hooks.main_window_did_init.append(_refresh_menus)
        gui_hooks.profile_did_open.append(_refresh_menus)
    except Exception:
        logger.exception("Failed to attach menu refresh hooks")


_init()
