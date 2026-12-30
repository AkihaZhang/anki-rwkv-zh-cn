# Pure-stdlib Fluent (.ftl) parser and evaluator for Anki's Python runtime.
# Covers messages, multiline patterns, variable interpolation, message references,
# string literals, and select expressions (including CLDR zh plural category "other").

from __future__ import annotations

import re
from collections.abc import Callable
from dataclasses import dataclass
from typing import Any

_MSG_START_RE = re.compile(r"^([a-zA-Z][a-zA-Z0-9_-]*)\s*=\s?(.*)$")
_IDENT_RE = re.compile(r"^[a-zA-Z][a-zA-Z0-9_-]*$")


@dataclass(frozen=True)
class _SelectExpr:
    selector: str  # "$var" or "msg-ref"
    variants: list[tuple[bool, str, list[Any]]]  # (is_default, key, pattern_parts)


def _strip_common_indent(lines: list[str]) -> list[str]:
    non_empty = [line for line in lines if line.strip()]
    if not non_empty:
        return lines
    min_indent = min(len(line) - len(line.lstrip(" ")) for line in non_empty)
    return [line[min_indent:] if len(line) >= min_indent else line for line in lines]


def _parse_ftl_messages(text: str) -> dict[str, str]:
    """Parse top-level Fluent messages into raw pattern strings."""
    messages: dict[str, str] = {}
    lines = text.replace("\r\n", "\n").split("\n")
    i = 0
    n = len(lines)
    while i < n:
        line = lines[i]
        if not line.strip() or line.lstrip().startswith("#"):
            i += 1
            continue
        m = _MSG_START_RE.match(line)
        if not m:
            i += 1
            continue
        key, first = m.group(1), m.group(2)
        block: list[str] = []
        has_inline = bool(first.strip())
        if has_inline:
            block.append(first)
        i += 1
        while i < n:
            nxt = lines[i]
            if not nxt.strip():
                # Keep blank lines only if another indented continuation follows.
                j = i + 1
                while j < n and not lines[j].strip():
                    j += 1
                if j < n and (lines[j].startswith(" ") or lines[j].startswith("\t")):
                    block.append("")
                    i += 1
                    continue
                break
            if nxt.startswith(" ") or nxt.startswith("\t"):
                if nxt.lstrip().startswith("."):
                    # Message attribute: skip attribute block.
                    i += 1
                    while i < n and (
                        not lines[i].strip() or lines[i].startswith("    ")
                    ):
                        if lines[i].strip() and not lines[i].startswith("    "):
                            break
                        i += 1
                    continue
                block.append(nxt)
                i += 1
            else:
                break

        if not has_inline:
            block = _strip_common_indent(block)
        elif len(block) > 1:
            tail = _strip_common_indent(block[1:])
            block = [block[0], *tail]
        while block and not block[-1].strip():
            block.pop()
        messages[key] = "\n".join(block)
    return messages


def _find_matching_brace(src: str, start: int) -> int:
    """Given src[start] == '{', return the index of its matching '}'."""
    depth = 0
    in_str = False
    i = start
    while i < len(src):
        ch = src[i]
        if in_str:
            if ch == "\\":
                i += 2
                continue
            if ch == '"':
                in_str = False
        else:
            if ch == '"':
                in_str = True
            elif ch == "{":
                depth += 1
            elif ch == "}":
                depth -= 1
                if depth == 0:
                    return i
        i += 1
    return -1


def _parse_select_body(selector: str, body: str) -> _SelectExpr:
    variants: list[tuple[bool, str, list[Any]]] = []
    # Split variant headers matching start of line: optionally '*', then '[key]'
    matches = list(re.finditer(r"(?m)^\s*(\*?)\[([^\]]+)\]\s?", body))
    for idx, m in enumerate(matches):
        is_default = m.group(1) == "*"
        key = m.group(2).strip()
        start = m.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(body)
        raw_val = body[start:end].rstrip("\n")
        if "\n" in raw_val:
            first, *rest = raw_val.split("\n")
            if first.strip():
                raw_val = "\n".join([first, *_strip_common_indent(rest)])
            else:
                raw_val = "\n".join(_strip_common_indent(rest))
        variants.append((is_default, key, _compile_pattern(raw_val)))
    return _SelectExpr(selector=selector.strip(), variants=variants)


def _compile_pattern(src: str) -> list[Any]:
    parts: list[Any] = []
    buf: list[str] = []
    i = 0
    n = len(src)
    while i < n:
        ch = src[i]
        if ch == "{":
            end = _find_matching_brace(src, i)
            if end == -1:
                buf.append(ch)
                i += 1
                continue
            if buf:
                parts.append("".join(buf))
                buf.clear()
            inner = src[i + 1 : end].strip()
            if "->" in inner:
                sel, rest = inner.split("->", 1)
                parts.append(_parse_select_body(sel, rest))
            elif (
                len(inner) >= 2
                and inner.startswith('"')
                and inner.endswith('"')
            ):
                parts.append(_unescape_str(inner[1:-1]))
            else:
                parts.append(("PLACEABLE", inner))
            i = end + 1
        else:
            buf.append(ch)
            i += 1
    if buf:
        parts.append("".join(buf))
    return parts


def _unescape_str(s: str) -> str:
    return (
        s.replace('\\"', '"')
        .replace("\\\\", "\\")
        .replace("\\n", "\n")
        .replace("\\t", "\t")
    )


def _format_number(val: int | float) -> str:
    if isinstance(val, bool):
        return str(val)
    if isinstance(val, int):
        return str(val)
    if val.is_integer():
        return str(int(val))
    return f"{val:.2f}".rstrip("0").rstrip(".")


def _lookup_var(name: str, args: dict[str, Any]) -> tuple[bool, Any]:
    if name in args:
        return True, args[name]
    snake = name.replace("-", "_")
    if snake in args:
        return True, args[snake]
    hyphen = name.replace("_", "-")
    if hyphen in args:
        return True, args[hyphen]
    return False, None


class FtlCatalog:
    """Compiled Fluent catalog supporting fast Python-side translation."""

    def __init__(self) -> None:
        self._raw: dict[str, str] = {}
        self._compiled: dict[str, list[Any]] = {}

    def add_ftl(self, text: str) -> None:
        parsed = _parse_ftl_messages(text)
        for key, raw in parsed.items():
            self._raw[key] = raw
            self._compiled[key] = _compile_pattern(raw)

    def __contains__(self, key: str) -> bool:
        return key in self._compiled

    def __len__(self) -> int:
        return len(self._compiled)

    def keys(self) -> list[str]:
        return list(self._compiled.keys())

    def format(
        self,
        key: str,
        args: dict[str, Any] | None = None,
        fallback_msg: Callable[[str], str | None] | None = None,
        _depth: int = 0,
    ) -> str | None:
        if _depth > 8:
            return None
        parts = self._compiled.get(key)
        if parts is None:
            return None
        return self._eval_parts(parts, args or {}, fallback_msg, _depth + 1)

    def _eval_parts(
        self,
        parts: list[Any],
        args: dict[str, Any],
        fallback_msg: Callable[[str], str | None] | None,
        depth: int,
    ) -> str:
        out: list[str] = []
        for part in parts:
            if isinstance(part, str):
                out.append(part)
            elif isinstance(part, _SelectExpr):
                out.append(self._eval_select(part, args, fallback_msg, depth))
            elif isinstance(part, tuple) and part[0] == "PLACEABLE":
                expr = part[1]
                if expr.startswith("$"):
                    found, val = _lookup_var(expr[1:], args)
                    if not found:
                        out.append("{" + expr + "}")
                    elif isinstance(val, (int, float)):
                        out.append(_format_number(val))
                    else:
                        out.append(str(val))
                elif _IDENT_RE.match(expr):
                    resolved = self.format(expr, args, fallback_msg, depth)
                    if resolved is None and fallback_msg is not None:
                        resolved = fallback_msg(expr)
                    out.append(resolved if resolved is not None else "{" + expr + "}")
                else:
                    out.append("{" + expr + "}")
        return "".join(out)

    def _eval_select(
        self,
        expr: _SelectExpr,
        args: dict[str, Any],
        fallback_msg: Callable[[str], str | None] | None,
        depth: int,
    ) -> str:
        val: Any = None
        if expr.selector.startswith("$"):
            found, val = _lookup_var(expr.selector[1:], args)
            if not found:
                val = None
        elif _IDENT_RE.match(expr.selector):
            val = self.format(expr.selector, args, fallback_msg, depth)
            if val is None and fallback_msg is not None:
                val = fallback_msg(expr.selector)

        str_val = ""
        num_val: float | None = None
        if isinstance(val, bool):
            str_val = "true" if val else "false"
        elif isinstance(val, (int, float)):
            num_val = float(val)
            str_val = _format_number(val)
        elif val is not None:
            str_val = str(val)

        default_parts: list[Any] | None = None
        chosen: list[Any] | None = None
        # 1. Exact numeric or string match
        for is_default, vkey, vparts in expr.variants:
            if is_default:
                default_parts = vparts
            if num_val is not None:
                try:
                    if float(vkey) == num_val:
                        chosen = vparts
                        break
                except ValueError:
                    pass
            if vkey == str_val:
                chosen = vparts
                break
        # 2. CLDR zh plural rule: every finite number maps to "other"
        if chosen is None and num_val is not None:
            for _is_default, vkey, vparts in expr.variants:
                if vkey == "other":
                    chosen = vparts
                    break
        # 3. Default '*' variant
        if chosen is None:
            chosen = default_parts
        if chosen is None:
            return ""
        return self._eval_parts(chosen, args, fallback_msg, depth)
