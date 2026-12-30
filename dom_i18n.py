# Copyright: AkihaZhang
# Route-scoped DOM localization for hardcoded English strings in JSchoreels/anki SvelteKit UIs.

from __future__ import annotations

import json

ALLOWED_ROUTE_PREFIXES: tuple[str, ...] = (
    "deck-options",
    "rwkv-dashboard",
    "graphs",
    "card-info",
    "dynamic-desired-retention-plot",
)

_DYNAMIC_DR_PLOT_EXACT: dict[str, str] = {
    "Dynamic DR Plot": "动态期望保留率图表",
    "Target": "目标",
    "Save DR": "保存 DR",
    "Fixed target DR": "固定目标 DR",
    "FSRS7 Eq. DR": "FSRS-7 等效 DR",
    "Avg ADR DR": "平均 ADR DR",
    "Dynamic DR policy and calibration are required.": "需要动态保留率策略与校准数据。",
    "Close": "关闭",
}

_DYNAMIC_DR_PLOT_PATTERNS: list[tuple[str, str]] = [
    (r"^Weight:\s*n/a$", "权重：无"),
    (r"^Weight:\s*(.+)$", "权重：$1"),
    (r"^Target\s+Fixed target DR$", "目标：固定目标 DR"),
    (r"^Target\s+FSRS7 Eq\. DR$", "目标：FSRS-7 等效 DR"),
    (r"^Target\s+Avg ADR DR$", "目标：平均 ADR DR"),
    (r"^Stability:\s*(.+)$", "稳定性：$1"),
    (r"^Difficulty:\s*(.+)$", "难度：$1"),
    (r"^DR:\s*(.+)$", "保留率：$1"),
]

_SIMULATOR_EXACT: dict[str, str] = {
    "ADR same-memorized saving": "ADR 同等记忆量节省",
    "ADR same-memorized range": "ADR 同等记忆量范围",
    "Comparison": "对比",
}

_SIMULATOR_PATTERNS: list[tuple[str, str]] = [
    (r"^(.+): RWKV time saving$", "$1：RWKV 节省用时"),
    (
        r"^(.+) average \((\d+)/(\d+) fixed-DR targets cheaper\)$",
        "平均 $1（$2/$3 个固定 DR 目标耗时更低）",
    ),
    (
        r"^([+\-]?\d+(?:\.\d+)?%?(?:\s*\S+)?)\s+to\s+([+\-]?\d+(?:\.\d+)?%?(?:\s*\S+)?)$",
        "$1 至 $2",
    ),
    (r"^Date:\s*(.+)$", "日期：$1"),
    (r"^In (\d+) Days$", "$1 天后"),
]

_DECK_OPTIONS_EXACT: dict[str, str] = {
    # LapseOptions / FsrsOptionsOuter / Addons / TextInputModal / ParamsInput
    "Allow same day review for (re)learning steps": "允许学习与重学阶段在当日复习",
    "Scheduler": "调度器",
    "Add-ons": "插件",
    "FSRS Parameters": "FSRS 参数",
    "Cancel": "取消",
    "OK": "确定",
    "Close": "关闭",
    # FsrsOptions
    "Include same-day reviews in FSRS-7": "在 FSRS-7 中包含当日复习",
    "Use scheduling penalties in FSRS-7 optimization": "在 FSRS-7 优化中使用调度惩罚",
    "Same-day reviews: Help Me Decide": "当日复习：帮我决定",
    "Dynamic DR (ADR)": "动态期望保留率（ADR）",
    "Clamp Unsupported Dynamic DR Targets": "限制超出校准范围的动态保留率目标",
    "ADR Policy Parameters": "ADR 策略参数",
    "Calibration Weights": "校准权重",
    "Calibration Avg ADR DRs": "校准平均 ADR 保留率",
    "Dynamic DR ADR policy parameters": "动态保留率 ADR 策略参数",
    "Dynamic DR calibration weights": "动态保留率校准权重",
    "Dynamic DR calibration average desired retentions": "动态保留率校准平均期望保留率",
    "Weight:": "权重：",
    "Bounds:": "范围：",
    "Visualize DR plot": "查看动态保留率图表",
    "Optimize Search Filter": "优化搜索筛选条件",
    "Evaluation Search Filter": "评估搜索筛选条件",
    "Same-Day Review Comparison": "当日复习对比",
    "Candidate": "候选方案",
    "Training targets": "训练目标",
    "All log loss": "全部对数损失",
    "All RMSE": "全部 RMSE",
    "Long-term log loss": "长期对数损失",
    "Long-term RMSE": "长期 RMSE",
    "Optimized with same-day reviews": "包含当日复习的优化结果",
    "Optimized without same-day reviews": "不包含当日复习的优化结果",
    "Not enough review history to compare same-day settings.": "复习记录不足，无法对比当日复习设置。",
    "No clear winner: both options have the same log loss on all targets and long-term-only targets.": "无明显优劣：两种方案在全部目标和仅长期目标上的对数损失相同。",
    "Optimization Result": "优化结果",
    "Metric": "指标",
    "Current": "当前",
    "Optimized": "优化后",
    "Delta": "变化",
    "Log loss": "对数损失",
    "RMSE (bins)": "RMSE（分箱）",
    "Custom Decay Table (FSRS-7 unsupported)": "自定义衰减表（FSRS-7 不支持）",
    "Load Custom Decay Table": "加载自定义衰减表",
    "Decay": "衰减",
    "(optimized)": "（已优化）",
    "Keep Current": "保留当前",
    "Use Optimized": "使用优化结果",
    "FSRS optimization failed": "FSRS 优化失败",
    "FSRS rejected these parameters during evaluation.": "FSRS 在评估时拒绝了这些参数。",
    "Anki cannot evaluate the current FSRS parameters, so it cannot compare them with the optimized parameters.": "Anki 无法评估当前 FSRS 参数，因此无法与优化后的参数进行对比。",
    "Anki cannot evaluate the optimized FSRS parameters, so it cannot show the optimization comparison.": "Anki 无法评估优化后的 FSRS 参数，因此无法显示优化对比结果。",
    "Please report this with the console details.": "请附带控制台详细信息反馈此问题。",
    "Leave the FSRS parameters field blank to use the default values, then optimize again.": "请将 FSRS 参数栏留空以使用默认值，然后重新优化。",
    "Dynamic DR (ADR) is enabled. Try disabling it and optimizing again to check whether it is involved.": "当前已启用动态期望保留率（ADR）。请尝试关闭它后重新优化，以排查是否与此有关。",
    "Some presets have incompatible FSRS parameters. Optimize All Presets needs to clear those fields first so the default parameters can be used.": "部分预设存在不兼容的 FSRS 参数。“优化所有预设”需要先清空这些参数栏，才能使用默认参数。",
    "Clear the incompatible FSRS parameters and continue?": "是否清空不兼容的 FSRS 参数并继续？",
    "Dynamic DR requires 15 ADR policy parameters and matching calibration arrays.": "动态期望保留率需要 15 个 ADR 策略参数以及匹配的校准数组。",
    "Dynamic DR requires valid retention bounds.": "动态期望保留率需要有效的保留率上下限。",
    "Dynamic DR target is outside the calibrated target range.": "动态期望保留率目标超出了已校准的目标范围。",
    "These FSRS-7 parameters were produced by an older preview version and have 35 values. Final FSRS-7 uses 34 values. Clear the field and optimize this preset, or run Optimize All Presets.": "这些 FSRS-7 参数由旧版预览版生成，包含 35 个数值。正式版 FSRS-7 使用 34 个数值。请清空该栏并优化此预设，或运行“优化所有预设”。",
    # RwkvOptions
    "Same-Day Repeats": "当日重复",
    "Reschedule Cards with RWKV-Curve Intervals": "使用 RWKV-Curve 间隔重新排程卡片",
    "Rescheduling Cards with RWKV-Curve Intervals...": "正在使用 RWKV-Curve 间隔重新排程卡片...",
    "Maintenance": "维护",
    "Build Cache": "构建缓存",
    "Rebuilding RWKV State...": "正在重建 RWKV 状态...",
    "Prepare Calibration Data": "准备校准数据",
    "Preparing Calibration Data...": "正在准备校准数据...",
    "Compare": "对比",
    "Compare RWKV with FSRS": "对比 RWKV 与 FSRS",
    "Rebuild RWKV review state from history.": "根据复习历史重建 RWKV 复习状态。",
    "Rebuild historical FSRS and RWKV predictions for calibration graphs.": "重建历史 FSRS 与 RWKV 预测结果以用于校准图表。",
    # SimulatorModal
    "FSRS / RWKV Efficiency Comparison (Experimental)": "FSRS / RWKV 效率对比（实验性）",
    "RWKV Desired Retention Simulator (Experimental)": "RWKV 期望保留率模拟器（实验性）",
    "RWKV sample cap": "RWKV 采样上限",
    "RWKV DR step": "RWKV 保留率步长",
    "RWKV state stride": "RWKV 状态步幅",
    "Use Dynamic DR (ADR)": "使用动态期望保留率（ADR）",
    "Blend Alpha (R vs Prev Grade)": "混合系数 Alpha（回忆率 vs 上次评分）",
    "Enforce monotonic H/G/E by R": "强制 困难/良好/简单 概率随回忆率单调变化",
    "Matrix (R/S, Again/Hard/Good/Easy)": "矩阵（R/S，重来/困难/良好/简单）",
    "Model": "模型",
    "Again": "重来",
    "Hard": "困难",
    "Good": "良好",
    "Easy": "简单",
    "Weights": "权重",
    r"Prev \ Next": r"上次 \ 下次",
    "R Bucket": "R 分桶",
    "P(Hard | R)": "P(困难 | R)",
    "P(Good | R)": "P(良好 | R)",
    "P(Easy | R)": "P(简单 | R)",
    "Final P(Hard | success)": "最终 P(困难 | 成功)",
    "Final P(Good | success)": "最终 P(良好 | 成功)",
    "Final P(Easy | success)": "最终 P(简单 | 成功)",
    "Again time": "重来用时",
    "Hard time": "困难用时",
    "Good time": "良好用时",
    "Easy time": "简单用时",
    "Weighted average time": "加权平均用时",
    "All S": "全部 S",
    "Fixed DR": "固定 DR",
    "Comparison did not return both scoring models": "对比未返回两个评分模型的结果",
    "Comparison did not return both answer models": "对比未返回两个作答模型的结果",
    **_SIMULATOR_EXACT,
    **_DYNAMIC_DR_PLOT_EXACT,
}

_DECK_OPTIONS_PATTERNS: list[tuple[str, str]] = [
    *_DYNAMIC_DR_PLOT_PATTERNS,
    (r"^Bounds:\s*(.+)$", "范围：$1"),
    (r"^Compute ADR values:\s*(.+)$", "计算 ADR 值：$1"),
    (
        r"^RWKV workload:\s*([0-9.]+%)\s*\((\d+/\d+)\)$",
        "RWKV 工作量模拟：$1 ($2)",
    ),
    (
        r"^(.+?)\s+Matrix \(R/S, Again/Hard/Good/Easy\)$",
        "$1矩阵（R/S，重来/困难/良好/简单）",
    ),
    (
        r"^Recommended:\s*include same-day reviews\.\s*All-target log loss changes by ([^,]+),\s*and long-term-only log loss changes by (.+?)\.$",
        "推荐：包含当日复习。全部目标的对数损失变化为 $1，仅长期目标的对数损失变化为 $2。",
    ),
    (
        r"^Recommended:\s*exclude same-day reviews\.\s*All-target log loss changes by ([^,]+),\s*but long-term-only log loss changes by (.+?)\.$",
        "推荐：不包含当日复习。全部目标的对数损失变化为 $1，但仅长期目标的对数损失变化为 $2。",
    ),
    (
        r"^Expected 0, 17, 19, 21, or 34 values, but found (\d+)\.$",
        "预期为 0、17、19、21 或 34 个数值，但实际找到 $1 个。",
    ),
    (r"^Non-finite value at position ([^.]+)\.$", "第 $1 处存在非有限数值。"),
    *_SIMULATOR_PATTERNS,
    (r"^(.+?)\s+\(Fixed DR\)$", "$1（固定 DR）"),
    (r"^(.+?)\s+\(run (\d+)\)$", "$1（第 $2 次）"),
]

_ROUTE_RULES: dict[str, tuple[dict[str, str], list[tuple[str, str]], bool]] = {
    "deck-options": (_DECK_OPTIONS_EXACT, _DECK_OPTIONS_PATTERNS, True),
    "dynamic-desired-retention-plot": (
        {
            **_DYNAMIC_DR_PLOT_EXACT,
            "Dynamic DR plot payload is missing.": "缺少动态保留率图表数据。",
            "Dynamic DR plot payload is invalid.": "动态保留率图表数据无效。",
        },
        _DYNAMIC_DR_PLOT_PATTERNS,
        False,
    ),
    "card-info": (
        {
            "Current": "当前",
            "Previous": "上一张",
            "Date Time": "日期时间",
            "RWKV computed R": "RWKV 计算回忆率 (R)",
            "RWKV : Answer Button Probability": "RWKV：评分按钮概率",
            "RWKV Curve Next S90": "RWKV-Curve 下次 S90",
            "FSRS Next S90": "FSRS 下次 S90",
            "RWKV : R After Review": "RWKV：复习后回忆率 (R)",
            "RWKV : R After 10min": "RWKV：10 分钟后回忆率 (R)",
            "Retrievability source": "回忆率来源",
        },
        [
            (r"^(.+)\s+\(RWKV unavailable\)$", "$1（RWKV 不可用）"),
            (r"^(.+)\s+\(RWKV disabled\)$", "$1（RWKV 已禁用）"),
            (r"^(.+)\s+\(RWKV backend unavailable\)$", "$1（RWKV 后端不可用）"),
        ],
        False,
    ),
    "rwkv-dashboard": (
        {
            "compact lowrank": "高压缩存储（compact lowrank）",
            "compact cards int4": "卡片压缩存储（compact cards int4）",
        },
        [
            (
                r"^(大型|小型|微型)\s*·\s*compact lowrank$",
                "$1模型 · 高压缩存储（compact lowrank）",
            ),
            (
                r"^(.+?)\s*·\s*compact lowrank$",
                "$1 · 高压缩存储（compact lowrank）",
            ),
            (
                r"^(大型|小型|微型)\s*·\s*compact cards int4$",
                "$1模型 · 卡片压缩存储（compact cards int4）",
            ),
            (
                r"^(.+?)\s*·\s*compact cards int4$",
                "$1 · 卡片压缩存储（compact cards int4）",
            ),
            (
                r"^(大型|小型|微型)\s*·\s*int8$",
                "$1模型 · 轻度压缩存储（int8）",
            ),
            (
                r"^(.+?)\s*·\s*int8$",
                "$1 · 轻度压缩存储（int8）",
            ),
            (
                r"^(大型|小型|微型)\s*·\s*f32$",
                "$1模型 · 全精度无压缩（f32）",
            ),
            (
                r"^(.+?)\s*·\s*f32$",
                "$1 · 全精度无压缩（f32）",
            ),
        ],
        False,
    ),
    "graphs": (_SIMULATOR_EXACT, _SIMULATOR_PATTERNS, False),
}


def match_route(path: str) -> str | None:
    if not isinstance(path, str):
        return None
    clean = path.strip()
    if not clean:
        return None
    for sep in ("?", "#"):
        if sep in clean:
            clean = clean.split(sep, 1)[0]
    clean = clean.lstrip("/")
    for prefix in ALLOWED_ROUTE_PREFIXES:
        if clean == prefix or clean.startswith(prefix + "/"):
            return prefix
    return None


def get_route_rules(
    route: str,
) -> tuple[dict[str, str], list[tuple[str, str]], bool] | None:
    return _ROUTE_RULES.get(route)


def build_dom_i18n_script(route: str) -> str:
    rules = _ROUTE_RULES.get(route)
    if rules is None:
        return ""
    exact, patterns, patch_dialogs = rules
    payload = json.dumps(
        {
            "route": route,
            "exact": exact,
            "patterns": patterns,
            "patchDialogs": patch_dialogs,
        },
        ensure_ascii=False,
    )
    return f"""(() => {{
  const cfg = {payload};
  const path = (window.location.pathname || "").replace(/^\\/+/, "");
  if (path !== cfg.route && !path.startsWith(cfg.route + "/")) {{
    return;
  }}

  const state = (window.__ankiRwkvZhCnDom = window.__ankiRwkvZhCnDom || {{
    lastAppliedText: new WeakMap(),
    lastAppliedAttrs: new WeakMap(),
    observer: null,
    applying: false,
    route: null,
    exact: Object.create(null),
    patterns: [],
    patchDialogs: false,
  }});

  state.route = cfg.route;
  state.exact = Object.assign(Object.create(null), cfg.exact);
  state.patterns = cfg.patterns.map(([src, repl]) => [new RegExp(src), repl]);
  state.patchDialogs = !!cfg.patchDialogs;

  const SKIP_TAGS = new Set([
    "SCRIPT",
    "STYLE",
    "NOSCRIPT",
    "TEXTAREA",
    "INPUT",
    "CODE",
    "PRE",
    "OPTION",
  ]);
  const ATTRS = ["title", "placeholder", "aria-label"];

  function shouldSkipElement(el) {{
    let cur = el;
    while (cur && cur.nodeType === 1) {{
      if (SKIP_TAGS.has(cur.tagName)) return true;
      if (cur.getAttribute && cur.getAttribute("contenteditable") === "true") {{
        return true;
      }}
      cur = cur.parentNode;
    }}
    return false;
  }}

  function translateCore(str) {{
    if (!str) return null;
    const norm = str.replace(/\\s+/g, " ").trim();
    if (!norm) return null;
    if (Object.prototype.hasOwnProperty.call(state.exact, norm)) {{
      return state.exact[norm];
    }}
    for (let i = 0; i < state.patterns.length; i++) {{
      const [re, repl] = state.patterns[i];
      if (re.test(norm)) {{
        return norm.replace(re, repl);
      }}
    }}
    return null;
  }}

  function translatePreservingWhitespace(raw) {{
    if (typeof raw !== "string" || !raw) return null;
    const m = /^(\\s*)([\\s\\S]*?)(\\s*)$/.exec(raw);
    if (!m) return null;
    const tr = translateCore(m[2]);
    if (tr === null) return null;
    return m[1] + tr + m[3];
  }}

  function translateDialogMessage(msg) {{
    if (typeof msg !== "string" || !msg) return msg;
    const whole = translateCore(msg);
    if (whole !== null) return whole;
    return msg
      .split("\\n")
      .map((line) => {{
        const res = translatePreservingWhitespace(line);
        return res !== null ? res : line;
      }})
      .join("\\n");
  }}

  function processTextNode(node) {{
    if (!node || node.nodeType !== 3) return;
    if (shouldSkipElement(node.parentNode)) return;
    const val = node.nodeValue;
    if (typeof val !== "string" || !val) return;
    if (state.lastAppliedText.get(node) === val) return;
    const next = translatePreservingWhitespace(val);
    if (next !== null && next !== val) {{
      node.nodeValue = next;
      state.lastAppliedText.set(node, next);
    }}
  }}

  function processAttributes(el) {{
    if (!el || el.nodeType !== 1) return;
    if (SKIP_TAGS.has(el.tagName)) return;
    if (el.getAttribute && el.getAttribute("contenteditable") === "true") return;
    let map = state.lastAppliedAttrs.get(el);
    for (let i = 0; i < ATTRS.length; i++) {{
      const attr = ATTRS[i];
      if (!el.hasAttribute || !el.hasAttribute(attr)) continue;
      const val = el.getAttribute(attr);
      if (typeof val !== "string" || !val) continue;
      if (map && map[attr] === val) continue;
      const next = translatePreservingWhitespace(val);
      if (next !== null && next !== val) {{
        el.setAttribute(attr, next);
        if (!map) {{
          map = Object.create(null);
          state.lastAppliedAttrs.set(el, map);
        }}
        map[attr] = next;
      }}
    }}
  }}

  function walkNode(root) {{
    if (!root) return;
    if (root.nodeType === 3) {{
      processTextNode(root);
      return;
    }}
    if (root.nodeType !== 1 && root.nodeType !== 9 && root.nodeType !== 11) {{
      return;
    }}
    if (root.nodeType === 1) {{
      if (shouldSkipElement(root)) return;
      processAttributes(root);
    }}
    const walker = document.createTreeWalker(
      root,
      NodeFilter.SHOW_ELEMENT | NodeFilter.SHOW_TEXT,
      null
    );
    let cur = walker.nextNode();
    while (cur) {{
      if (cur.nodeType === 3) {{
        processTextNode(cur);
      }} else if (cur.nodeType === 1) {{
        processAttributes(cur);
      }}
      cur = walker.nextNode();
    }}
  }}

  function applyAll() {{
    if (state.applying) return;
    state.applying = true;
    try {{
      if (document.documentElement) {{
        walkNode(document.documentElement);
      }}
    }} finally {{
      state.applying = false;
    }}
  }}

  if (state.patchDialogs && !window.__ankiRwkvZhCnDialogsPatched) {{
    window.__ankiRwkvZhCnDialogsPatched = true;
    if (typeof window.alert === "function") {{
      const origAlert = window.alert.bind(window);
      window.alert = function (msg) {{
        return origAlert(translateDialogMessage(String(msg ?? "")));
      }};
    }}
    if (typeof window.confirm === "function") {{
      const origConfirm = window.confirm.bind(window);
      window.confirm = function (msg) {{
        return origConfirm(translateDialogMessage(String(msg ?? "")));
      }};
    }}
  }}

  if (!state.observer && document.documentElement) {{
    state.observer = new MutationObserver((mutations) => {{
      if (state.applying) return;
      state.applying = true;
      try {{
        for (let i = 0; i < mutations.length; i++) {{
          const m = mutations[i];
          if (m.type === "characterData") {{
            processTextNode(m.target);
          }} else if (m.type === "attributes") {{
            processAttributes(m.target);
          }} else if (m.type === "childList" && m.addedNodes) {{
            for (let j = 0; j < m.addedNodes.length; j++) {{
              walkNode(m.addedNodes[j]);
            }}
          }}
        }}
      }} finally {{
        state.applying = false;
      }}
    }});
    state.observer.observe(document.documentElement, {{
      childList: true,
      subtree: true,
      characterData: true,
      attributes: true,
      attributeFilter: ATTRS,
    }});
  }}

  applyAll();
  setTimeout(applyAll, 150);
}})();"""
