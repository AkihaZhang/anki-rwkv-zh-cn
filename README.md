# Anki-RWKV 简体中文汉化

为 [JSchoreels/anki](https://github.com/JSchoreels/anki)（FSRS-7 / RWKV 分支）提供完整的简体中文（`zh-CN`）汉化插件与标准 Fluent (`.ftl`) 翻译文件，共覆盖 **604** 条上游缺失词条（603 条来自 `release/rwkv-setup` + 1 条 `build.127` 兼容词条）。

## 汉化范围

- **Qt 原生界面（80 条）**：`Anki-RWKV 数据捐赠活动` 弹窗与菜单、推荐兼容插件列表、测试版/便携版更新提示、执行日志导出等。
- **Svelte 网页界面（523 + 1 条）**：牌组选项（FSRS-7 / RWKV 模型、存储精度、间隔、重复保护、对比模拟、会话预览）、RWKV 仪表盘（每日回忆率、校准、工作量预测、设置向导）、卡片信息、牌组悬浮提示等。

| 文件 | 条数 |
| --- | ---: |
| `ftl/core/deck-config.ftl` | 303 |
| `ftl/core/statistics.ftl` | 202 |
| `ftl/core/card-stats.ftl` | 9 |
| `ftl/core/decks.ftl` | 7 |
| `ftl/core/database-check.ftl` | 1 |
| `ftl/core/preferences.ftl` | 1 |
| `ftl/qt/qt-misc.ftl` | 56 |
| `ftl/qt/addons.ftl` | 23 |
| `ftl/qt/profiles.ftl` | 1 |
| `ftl/compat/statistics.ftl` | 1 |

## 安装方式（macOS / Windows / Linux 通用）

1. 确保 Anki 的界面语言已设置为 **简体中文**（`zh_CN`）。
2. 前往本仓库 [Releases](https://github.com/AkihaZhang/anki-rwkv-zh-cn/releases) 下载最新的 `anki_rwkv_zh_cn-v0.1.0.ankiaddon`。
3. 双击 `.ankiaddon` 文件，或在 Anki 中打开 **工具 → 插件 → 本地安装…** 选择该文件。
4. 重启 Anki 即可生效。

## 卸载或禁用

在 Anki 中打开 **工具 → 插件**，禁用或删除 **Anki-RWKV 简体中文汉化**（`anki_rwkv_zh_cn`），重启 Anki 即可完全还原。

## 工作原理

- 纯 Python 标准库实现，无第三方依赖。
- 通过 `anki._backend.Translations._translate` 拦截 Python/Qt 端调用，并使用内置轻量 Fluent 评估器（`ftl_eval.py`）格式化词条。
- 通过 `anki._backend.RustBackend.i18n_resources_raw` 向 Svelte WebView 注入 `zh-CN` `.ftl` 资源（同时支持 `modules=[]` 全量加载与按模块加载，不影响其他语言）。
- 所有 `.ftl` 文件均已通过 `fluent.syntax` 零错误解析、变量/引用一致性校验与 `fluent.runtime` 运行时输出交叉校验。

## 目录结构

- `manifest.json` / `__init__.py` / `ftl_eval.py`：Anki 插件入口与纯标准库 Fluent 评估器。
- `ftl/core/`、`ftl/qt/`：与 Anki 上游一致的标准 Fluent 目录结构，可直接用于上游本地化贡献。
- `ftl/compat/`：`build.127` 单独兼容的旧词条（`statistics-rwkv-predictions`）。

## 许可协议

本项目采用 BSD 3-Clause License 开源，见 [LICENSE](./LICENSE)。
