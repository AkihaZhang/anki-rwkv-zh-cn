deck-config-include-suspended-cards-in-learnable-pool = 将已暂停的卡片纳入可学习池
deck-config-include-suspended-cards-in-learnable-pool-tooltip =
    使用此预设的牌组中已暂停的卡片可占用「每日新卡片上限」的名额。
    作答其中一张卡片会将其取消暂停并消耗一个新卡片名额。先前已学习过的卡片会从其原有调度状态继续。
deck-config-suspended-card-order = 已暂停卡片顺序
deck-config-suspended-card-order-tooltip =
    选择哪一组卡片优先填充可用的新卡片名额。两者均有卡片时，「混合」会在两组之间交替选取。如果按笔记字段抽取，「混合」会按该字段将两组一起排序；任一「优先」选项则会分别对两组进行排序。
deck-config-suspended-before-new = 已暂停优先于新卡片
deck-config-new-before-suspended = 新卡片优先于已暂停
deck-config-suspended-order-mixed = 混合
deck-config-same-day-reviews-ignore-review-limit = 当日复习不受复习上限影响
deck-config-same-day-reviews-ignore-review-limit-tooltip =
    在当前调度日内已作答过的卡片，即使达到每日最大复习上限后仍可再次显示。
    重复作答不会减少当天可用的其他复习卡片数量。日内学习与重学卡片本身即遵循此规则。
deck-config-leech-only-if-young = 仅在变回年轻卡片时标记
deck-config-leech-only-if-young-tooltip =
    启用后，仅当在达到设定阈值且按下「重来」使卡片变回年轻卡片时，才将其标记为记忆难点：
    使用 FSRS 时稳定性小于 21 天，或未使用 FSRS 时当前间隔小于 21 天。
deck-config-new-gather-priority-tooltip-3 =
    `牌组`：从顶部开始依次从每个子牌组中抽取卡片。每个子牌组内按位置升序抽取。如果已达到所选牌组的每日上限，可能会在检查完所有子牌组之前停止。此顺序在大型集合中速度最快，并可让你优先学习靠上的子牌组。
    
    `牌组，然后随机笔记`：类似 `随机笔记`，但会像 `牌组` 一样按顺序遍历子牌组，在每个子牌组内随机挑选笔记并抽取其所有卡片。
    
    `按位置升序`：按位置（due #）升序抽取卡片，通常是较早添加的优先。
    
    `按位置降序`：按位置（due #）降序抽取卡片，通常是较晚添加的优先。
    
    `笔记字段（升序/降序）`：按所选笔记字段的当前值抽取和显示卡片。数值按大小排序。
    
    `记忆可保留性升序/降序（RWKV）`：当 RWKV 队列评分可用时，按 RWKV 记忆可保留性抽取卡片。没有 RWKV 评分的卡片回退为按位置升序。这些是仅桌面端可用的 RWKV 抽取模式。
    
    `随机笔记`：随机挑选笔记，然后抽取其所有卡片。
    
    `随机卡片`：按随机顺序抽取卡片。
deck-config-note-field-ascending = 笔记字段（升序）
deck-config-note-field-descending = 笔记字段（降序）
deck-config-note-field = 笔记字段
deck-config-note-type-sort-field = 笔记模板的排序字段
deck-config-note-field-tooltip =
    按名称选择字段，或使用每种笔记模板的排序字段。数字排在前面并按数值大小排序；文本随后按不区分大小写的顺序排序；空白和缺失字段在升序和降序中均排在最后。
deck-config-intraday-step-priority = 日内学习/复习顺序
deck-config-intraday-step-priority-tooltip =
    使用 FSRS 记忆可保留性或相对逾期度排序时，可将已到期的日内学习和重学卡片显示在其他卡片之前或之后，各组内部仍保持所选排序。「混合」会将它们留在同一排序队列中。未来的学习阶段仍需等到期时间。使用其他复习排序方式时，已到期的日内学习卡片默认优先。
# Gather new cards ordered by RWKV retrievability percentage, ascending (0% to 100%, least retrievable to most easily retrievable).
deck-config-new-gather-priority-ascending-retrievability = 按记忆可保留性升序（RWKV）
# Gather new cards ordered by RWKV retrievability percentage, descending (100% to 0%, most easily retrievable to least retrievable).
deck-config-new-gather-priority-descending-retrievability = 按记忆可保留性降序（RWKV）
deck-config-fsrs-minimum-interval-tooltip =
    FSRS 当日学习与重学卡片的最小间隔，例如 1s、1m、1h 或 1d。
deck-config-rwkv-model-and-storage = 模型与存储
deck-config-rwkv-profile-settings-scope = 仅适用于此电脑上当前配置文件中的所有牌组，这些设置不会同步。保存不同的模型后，系统会在需要时提示重建 RWKV 状态。
deck-config-rwkv-precision = 存储精度
deck-config-rwkv-model = 预测模型
deck-config-rwkv-model-sm40 = SM40 — 较小模型
deck-config-rwkv-model-sm36 = SM36 Muon
deck-config-rwkv-model-sm55 = SM55 — 上一版较小模型
deck-config-rwkv-model-sm56 = 上一版较小模型（SM56）
deck-config-rwkv-model-sm72 = 上一版较小模型（SM72，从第 15 轮冷却）
deck-config-rwkv-model-sm72e20 = 上一版较小模型（SM72，从第 20 轮冷却）
deck-config-rwkv-model-sm92 = 发布版展示时重训模型（SM92）
deck-config-rwkv-model-big = Big
deck-config-rwkv-model-small = Small
deck-config-rwkv-model-tiny = Tiny
deck-config-rwkv-model-size-heading = 模型大小
deck-config-rwkv-model-estimate-summary = { $cards } 张卡片和 { $notes } 条笔记的估算模型状态。
deck-config-rwkv-model-estimate-no-counts = 估算模型状态
deck-config-rwkv-model-per-card-note = 每张卡片 + 笔记 { $size }
deck-config-rwkv-model-per-card-note-range = 基于基准集合的平均值。存储状态会随卡片作答次数增长：首次作答后约 { $low }，到第 16 次作答后最高约 { $high }。
deck-config-rwkv-model-state-ram-disk = 估算状态内存 / 磁盘占用
deck-config-rwkv-model-state-unavailable = 暂无估算
deck-config-rwkv-model-both-separate = 两种调度器 · 独立模型
deck-config-rwkv-model-both-shared = 两种调度器 · 共享单一模型
deck-config-rwkv-model-curve-only = 仅 Curve
deck-config-rwkv-model-instant-only = 仅 Instant
deck-config-rwkv-model-logloss = LogLoss
deck-config-rwkv-model-curve-label = Curve
deck-config-rwkv-model-instant-label = Instant
deck-config-rwkv-model-baseline = 基准
deck-config-rwkv-model-not-used = 未使用
deck-config-rwkv-model-rebuild-baseline = 模型重放时间：基准
deck-config-rwkv-model-rebuild-saving = 模型重放时间减少约 { $percent }%
deck-config-rwkv-model-loss-legend = LogLoss 和重放时间基于 2026 年 11 月的模型。LogLoss 为相同调度设置下相对于 Big 的值，越低越好。
deck-config-rwkv-model-estimates-help = 关于这些估算
deck-config-rwkv-model-estimates-explanation = 状态估算基于当前配置文件的卡片与笔记数量以及所选存储精度。仅包含模型状态本身，不含模型权重、共享状态、缓存开销或其他 Anki 内存与磁盘占用。当部分卡片没有状态时，实际占用可能更低。
deck-config-rwkv-model-estimates-loss = 工厂基准 LogLoss 来自 722 名留出测试用户；不同集合的数值可能有所不同。
deck-config-rwkv-model-estimates-rebuild = 重放时间对比采用带有 8 位低秩因子的合成基准，不包含历史记录加载与缓存写入。实际结果取决于你的电脑性能与复习历史。
deck-config-rwkv-model-sm92-description = 自早期版本保留：两种调度器共用一个模型。可在上方选择尺寸以切换。
deck-config-rwkv-single-model = RWKV 使用单一模型
deck-config-rwkv-single-model-explanation = 当你的预设同时使用 RWKV-Instant 和 RWKV-Curve（包括将 Curve 作为 Instant 的回退）时，两者通常会各自使用所选尺寸的独立模型。开启此项可让两者共用该尺寸的 Curve 模型：内存占用更低，但 Instant 预测精度会略低。
deck-config-rwkv-single-model-instant-only = 如果仅使用 Instant 而不使用 Curve，则该尺寸的 Instant 模型始终单独运行。FSRS 会提供到期日期和记忆状态，且 RWKV 工作量模拟不可用。
deck-config-rwkv-workload-needs-curve = RWKV 工作量模拟需要 RWKV-Curve。请在预设中开启 RWKV-Curve（作为主调度器或 RWKV-Instant 的回退）并保存后再进行模拟。
deck-config-rwkv-model-size-migration = 保存时，早期版本中保存的旧小型模型将自动切换为 Small。
# Preserve the links and URL variables.
deck-config-rwkv-model-results = 评测结果：<a href="{ $factory }">模型工厂结果</a> · <a href="{ $backup }">匹配备份对比</a>
deck-config-rwkv-f32 = f32 — 全精度回退
deck-config-rwkv-int8 = int8 — 卡片与笔记
deck-config-rwkv-int4-cards-int8-notes = int4 卡片 + int8 笔记 — 默认
deck-config-rwkv-precision-explanation = 适用于此配置文件在内存和磁盘中的卡片与笔记状态。计算过程仍保持全精度。int4 卡片 + int8 笔记可节省更多内存，但可能略微影响预测结果；笔记状态仍保留为 int8。
deck-config-rwkv-description =
    RWKV 是一种神经网络模型，旨在更准确地预测记忆可保留性（即记住卡片的概率）。
    它包含两种变体：Curve 用于设定作答间隔，Instant 用于挑选复习卡片。推荐使用 Instant，但它会实时根据你的复习情况调整，因此学习过程中到期数量可能会明显波动。建议同时设置每日复习上限。
deck-config-rwkv-read-more = 了解更多关于 RWKV
deck-config-rwkv-recommended = 推荐
deck-config-rwkv-instant-subtitle = 复习队列
deck-config-rwkv-curve-subtitle = 作答间隔
deck-config-rwkv-instant-description =
    Instant 会替代 FSRS 与 Curve 来选择复习卡片；已排定的到期日期将被忽略。
deck-config-rwkv-curve-description =
    Curve 会用 RWKV 日期替代 FSRS 到期日期，适合同步到移动端继续学习。Instant 会忽略这些日期。
deck-config-rwkv-review-enabled = 使用 RWKV-Curve 计算作答间隔
deck-config-rwkv-review-enabled-tooltip =
    在此电脑上使用 RWKV-Curve 计算「重来」「困难」「良好」「简单」的下次间隔。这不会启用 RWKV-Instant 复习队列排序，队列排序由独立选项控制。其他设备仍继续使用 FSRS 或 SM-2。
deck-config-rwkv-review-enforce-grade-order = 强制保持 重来 ≤ 困难 ≤ 良好 ≤ 简单 间隔顺序
deck-config-rwkv-review-enforce-grade-order-tooltip =
    让「重来」「困难」「良好」「简单」保持合理的间隔顺序。当 RWKV 的四项预测出现冲突时，Anki 会在选定间隔前温和地平衡这些预测。关闭此项可直接使用原始 RWKV-Curve 结果。
deck-config-rwkv-review-instant-order = 使用 RWKV-Instant 选择复习卡片
deck-config-rwkv-review-instant-order-recommended = 推荐：使用「按记忆可保留性升序」或「随机」
deck-config-rwkv-review-instant-order-tooltip =
    RWKV 决定哪些复习卡片已准备就绪，你所选的复习排序方式则决定这些卡片的展示顺序。根据你记住某张卡片的估算概率是否已降至期望的记忆保留率，该卡片可能会提前于原到期日出现，也可能会延后。此设置独立于 RWKV-Curve：关闭 Curve 可保留 FSRS 间隔，或关闭此项以仅使用 RWKV-Curve 间隔而不使用 RWKV-Instant 选卡。
deck-config-rwkv-review-minimum-reviews-per-day = 每日最低复习数
deck-config-rwkv-review-minimum-reviews-per-day-tooltip =
    如果 RWKV-Instant 选出的到期复习少于此每日目标，会从当前牌组及其子牌组中提前拉取记忆可保留性最低的复习卡片，直至达到目标。今日已完成的复习也会计入目标。常规的每日最大复习上限和当日重复保护仍继续生效。
    
    选择「此牌组」可设置独立下限，选择「预设」可使用共享下限，选择「仅今日」可仅更改当前牌组截至下一学习日的下限。设为 0 即可禁用下限。
deck-config-rwkv-review-new-cards-ignore-minimum-reviews = 新卡片忽略最低复习数
deck-config-rwkv-review-new-cards-ignore-minimum-reviews-tooltip =
    统计到期复习后，在每日复习上限内为新卡片预留名额。RWKV-Instant 会使用剩余空间提前拉取复习卡片以达到下限。新卡片绝不会计入最低复习数。
    
    「新卡片/复习顺序」决定新卡片何时出现。当下限为 0 或开启了「新卡片不受复习上限影响」时，此选项会被禁用。
deck-config-rwkv-review-respect-subdeck-minimums = 同时遵循子牌组最低复习数
deck-config-rwkv-apply-respect-subdeck-minimums-to-children = 保存时将此设置应用到所有子牌组
deck-config-rwkv-review-respect-subdeck-minimums-tooltip =
    学习此牌组时，同时满足其直接子牌组设置的最低复习数。子牌组也可以通过开启此选项来遵循其下级子牌组的下限。为子牌组下限选出的复习会计入当前牌组的下限，但也可能超出该下限。关闭此项则对整个牌组树统一使用当前牌组的下限。此选项归属于牌组而非预设；保存时可一键应用到所有子牌组。
deck-config-rwkv-review-candidate-refresh = 使用更快的近似队列更新
deck-config-rwkv-review-candidate-refresh-tooltip =
    在开启下一张卡片预计算时，此选项可加快大型牌组的队列更新速度。首次全量更新后，RWKV 会重新检查一批卡片（默认 512 张）。
    在按记忆可保留性升序模式下，它会重新检查估算回忆率最低的卡片，并轮换纳入邻近卡片。批处理之外的卡片可能会在队列仍使用旧估算时成为最佳下一张复习卡。
    
    在某个牌组上进行的四次 2,000 次复习模拟会话中（两种队列均开启下一卡预计算），1,024 张批处理有 99.25% 的时间与全量更新选出相同的卡片，99.91% 的时间位于全量队列前五名之内。这些会话中首次出现差异分别在第 717 至 1,444 次作答后；换用不同的评分序列时，最早在第 37 次作答后出现差异。
deck-config-rwkv-review-precompute-next-card = 在作答当前卡片前预计算下一张卡片
deck-config-rwkv-review-precompute-next-card-tooltip =
    更新已作答卡片的评分，其余卡片先沿用你作答前计算好的评分，随后在后台更新队列。这样能更快显示下一张卡片。当队列必须重建时，Anki 仍会等待完成。
    关闭此项则会在每次作答后、选择下一张卡片前执行全量队列更新。此选项会在所有排序模式下检查哪些复习已到期。
deck-config-rwkv-review-refresh-interval = 更新 RWKV 队列的间隔
deck-config-rwkv-review-refresh-interval-tooltip =
    每次更新 RWKV 队列之间等待的作答次数。设为 1 表示每次作答后都更新队列。较大的值可减少复习时 RWKV 的计算开销，但在两次更新之间队列可能会使用较旧的估算。关闭预计算时，Anki 在所有排序模式下都会在每次作答后更新。
deck-config-rwkv-review-refresh-on-exit = 复习结束后更新 RWKV 队列
deck-config-rwkv-review-refresh-on-exit-tooltip =
    如果你至少作答了一张卡片，退出复习器时会在后台更新 RWKV 估算，以便为下一次学习准备好最新的队列。
deck-config-scheduler-review = 复习调度器
deck-config-scheduler-enable-fsrs = 基于机器学习的调度
deck-config-scheduler-disabled = 此集合已禁用机器学习调度。选择任一模型即可启用；RWKV 设置保持独立。
deck-config-scheduler-due-dates = 回退
deck-config-scheduler-due-dates-description = 为移动端同步和统计信息写入到期日期。Instant 会独立于这些日期选择复习卡片。
deck-config-scheduler-recommended = 推荐：{ $scheduler }
deck-config-apply-schedule-to-all-presets = 将调度设置应用到所有预设
deck-config-apply-schedule-description = 选择要从当前预设复制的内容。点击牌组选项中的「保存」以保存更改。
deck-config-copy-scheduler = 调度器
deck-config-copy-scheduler-description = 所选的复习调度器。
deck-config-copy-fallback = 回退
deck-config-copy-fallback-description = RWKV-Instant 预设的到期日期计算器。其他复习调度器会自行计算到期日期。
deck-config-copy-settings = 设置
deck-config-copy-settings-description = FSRS 和 RWKV 预设模型设置，包括参数、间隔限制、优化选项、动态 DR 与重复间隔。
deck-config-copy-retention = 期望的记忆保留率
deck-config-copy-retention-description = 预设的期望记忆保留率。牌组专属的保留率覆盖项保持不变。
deck-config-apply-schedule = 应用
deck-config-fsrs-description =
    FSRS 会利用你的复习历史预测记忆可保留性，并按你期望的记忆保留率安排复习。平均而言，FSRS-7 的预测比 FSRS-6 更准确。
deck-config-fsrs-read-more = 了解更多关于 FSRS
deck-config-rwkv-review-allow-same-day-review = 允许同一卡片在当天重复出现
deck-config-rwkv-review-allow-same-day-review-tooltip =
    当卡片的估算回忆概率低于或等于你期望的记忆保留率时，RWKV 可能会在当天稍后再次显示它。关闭此项后，已作答过的复习卡片直到第二天才再次出现。
# The variables become editable number fields that include their units.
deck-config-rwkv-repeat-spacing = 重复前至少间隔 { $reviews-field } 且经过 { $seconds-field }
deck-config-rwkv-repeat-spacing-title = 重复复习最小间隔
deck-config-rwkv-repeat-spacing-tooltip =
    RWKV 重复展示同一张卡片前，必须同时满足两个下限：所选牌组树内已完成的其他复习次数，以及距该卡片上次复习经过的时间。其他复习次数限制会在下一学习日自动停止生效。任一项设为 0 即可移除该下限。
deck-config-rwkv-repeat-reviews-unit =
    { $count ->
        [one] 次复习
       *[other] 次复习
    }
deck-config-rwkv-repeat-seconds-unit =
    { $count ->
        [one] 秒
       *[other] 秒
    }
deck-config-rwkv-review-min-intervening-reviews = 重复前最少其他复习次数
deck-config-rwkv-review-min-intervening-reviews-tooltip =
    RWKV 再次展示同一张卡片前必须先复习的其他卡片数量。0 表示无下限。如果同时设置了最短时间，两项限制都必须满足。
deck-config-rwkv-review-min-elapsed-secs = 重复前最少等待秒数
deck-config-rwkv-review-min-elapsed-secs-tooltip =
    RWKV 再次展示同一张卡片前必须等待的时间。0 表示无下限。如果同时设置了最少其他复习次数，两项限制都必须满足。
deck-config-rwkv-review-first-review-elapsed-from-card-creation = 根据创建时间预测新卡片的 R
deck-config-rwkv-review-first-review-elapsed-from-card-creation-tooltip =
    在新卡片首次学习复习前，使用自创建以来经过的时间预测 R。首次作答会记录为耗时未知，因此创建时间不会影响后续预测。此选项始终启用。
deck-config-rwkv-review-dynamic-preset-replay = 动态预设插件支持
deck-config-rwkv-review-dynamic-preset-replay-tooltip =
    重建复习历史时，RWKV 默认只会解析每张卡片当前的插件预设一次。仅当插件可能随时间在预设间移动卡片时才开启此项；届时 RWKV 会在每次历史复习时重新应用插件规则。关闭时将复用最初解析出的预设。
deck-config-load-balancer-enabled = 启用负载均衡器
deck-config-review-fuzz-enabled = 启用复习模糊偏移
deck-config-load-balancer-enabled-tooltip = 在可用的模糊偏移范围内重新分配按天计算的复习间隔，以平滑每日工作量。会影响整个集合。
deck-config-review-fuzz-enabled-tooltip = 为此预设启用复习模糊窗口。关闭后，按天计算的复习间隔将不添加模糊偏移。
deck-config-review-fuzz-title = 复习模糊偏移
deck-config-review-fuzz-base = 基础模糊值（天）
deck-config-review-fuzz-factor-short = 模糊系数（2.5–7 天）
deck-config-review-fuzz-factor-mid = 模糊系数（7–20 天）
deck-config-review-fuzz-factor-long = 模糊系数（20+ 天）
deck-config-review-fuzz-preview = 复习模糊偏移预览
deck-config-default-fuzz = 默认模糊偏移
deck-config-current-fuzz = 当前模糊偏移
deck-config-selected-fuzz = 所选模糊偏移
deck-config-save-and-close = 保存并关闭
deck-config-description-new-handling2 = 按 Markdown 解析
deck-config-fsrs-version = FSRS 版本
deck-config-new-card-intervals = 新卡片毕业间隔
deck-config-current-dr = 当前 DR
deck-config-selected-dr = 所选 DR
deck-config-again-then-good = 重来 -> 良好
deck-config-again-then-again = 重来 -> 重来
deck-config-good-then-again = 良好 -> 重来
deck-config-good-then-good = 良好 -> 良好
deck-config-saving-optimized-presets = 正在保存已优化的预设：{ $current_count }/{ $total_count }…
deck-config-rescheduling-cards = 正在重新排程卡片：{ $current_cards_count }/{ $total_cards_count }…
deck-config-workload-factor-note = 仅适用于基于 FSRS 间隔的工作量。
deck-config-fsrs-simulator-radio-weighted-memorized = R*f(S)
deck-config-fsrs-simulator-radio-weighted-efficiency = 净 R*f(S)/t
deck-config-fsrs-simulator-split-by-preset = 按当前预设拆分
deck-config-fsrs-simulator-weighted-memorized-tooltip = { $memorized } R*f(S)
deck-config-fsrs-simulator-weighted-ratio-tooltip = 每小时净 R*f(S)：{ $time }
deck-config-rwkv-comparison-learner = 模拟学习者
deck-config-rwkv-comparison-learner-fsrs = 基于 FSRS 的学习者
deck-config-rwkv-comparison-learner-rwkv = 基于 RWKV 的学习者
deck-config-rwkv-comparison-scorer = 记忆量估算模型
deck-config-rwkv-comparison-scenario = 表现情景
deck-config-rwkv-comparison-steady = 稳定
deck-config-rwkv-comparison-temporary-drop = 暂时下降：中间三分之一 −15 个百分点
deck-config-rwkv-comparison-persistent-drop = 持续下降：前三分之一后 −15 个百分点
deck-config-rwkv-comparison-temporary-improvement = 暂时提升：中间三分之一 +10 个百分点
deck-config-rwkv-comparison-steady-short = 稳定
deck-config-rwkv-comparison-temporary-drop-short = 暂时下降
deck-config-rwkv-comparison-persistent-drop-short = 持续下降
deck-config-rwkv-comparison-temporary-improvement-short = 暂时提升
deck-config-rwkv-comparison-sample = 抽样卡片数（0 表示全部）
deck-config-rwkv-comparison-step = 记忆保留率步长（百分点）
deck-config-rwkv-comparison-runs = 配对模拟轮次
deck-config-rwkv-comparison-both-learners = 对比两种作答模型
deck-config-rwkv-comparison-graph-learner = 图表使用的作答模型
deck-config-rwkv-comparison-both-run-learner = 两种作答模型
deck-config-rwkv-comparison-graph-answer-note = 配对运行时，图表显示所选的作答模型；单模型运行保持其原始作答模型。
deck-config-rwkv-comparison-agreement-min-retention = 一致性表中显示的最低保留率（%）
deck-config-rwkv-comparison-agreement-title = 调度器净效率一致性
deck-config-rwkv-comparison-agreement-help =
    每个单元格在相同的请求保留率下对比 RWKV 调度与 FSRS 调度。
    两行分别使用 FSRS 和 RWKV 预测作答；每行依次显示使用 FSRS 和 RWKV 估算记忆量时的百分比变化。
    只有全部四项对比意见一致才判定胜出。显示为 0.0% 的差异计为平局。若复习时间为 0 或 FSRS 效率不为正，则百分比显示为不可用。
    这些是未经平滑处理的模拟平均值，并不构成真实优势的证明；微小差异可能只是噪声。平滑图表不会改变此表。
    如需对比不同周期，请修改模拟天数并重新运行。每一行都会保留其各自的设置与卡片抽样。
deck-config-rwkv-comparison-agreement-run = 第 { $run } 次运行：{ $preset }，{ $days } 天
deck-config-rwkv-comparison-agreement-retention = 请求记忆保留率
deck-config-rwkv-comparison-agreement-fsrs = FSRS 调度器更高
deck-config-rwkv-comparison-agreement-rwkv = RWKV 调度器更高
deck-config-rwkv-comparison-agreement-mixed = 结果不一 / 平局
deck-config-rwkv-comparison-agreement-unavailable = 不可用
deck-config-rwkv-comparison-agreement-fsrs-answers = FSRS 作答
deck-config-rwkv-comparison-agreement-rwkv-answers = RWKV 作答
deck-config-rwkv-comparison-agreement-memory-order = 记忆估算：FSRS / RWKV
deck-config-rwkv-comparison-agreement-empty = 没有达到或高于最低阈值的已测保留率。
deck-config-rwkv-comparison-agreement-both-help = 同时运行两种作答模型耗时更久；两者使用相同的卡片、初始状态、情景和背景复习。
deck-config-rwkv-comparison-assumptions =
    两种调度器使用相同的卡片、初始到期日、模拟学习者以及各档位平均耗时。两种模型会根据各自调度器的模拟作答来估算记忆量；切换评分模型无需重新运行。
    其他卡片过去一年的复习会作为 RWKV 的固定背景活动回放（包括无复习基线）。学习者与背景活动仍属假设条件，抽样结果仅为估算，单次配对运行可能存在噪声。
    卡片越多、步长越细、背景复习越多、运行轮次越多，耗时越长。复习顺序采用近似计算。
    按天对比排除了模拟学习与重学阶段、轻松日、动态保留率、预设切换以及 RWKV-Instant 队列。
deck-config-rwkv-comparison-run-details = 第 { $run } 次运行，{ $preset }，{ $learner }，{ $scenario }：已模拟 { $sampled } / { $total } 张卡片；{ $estimated } 张抽样卡片使用估算的 FSRS 状态；一年背景模式含 { $background } 次复习；{ $days } 天，{ $runs } 轮配对运行，{ $step } 百分点保留率步长。
deck-config-rwkv-comparison-matched-memory-help =
    图表对比的是相同的请求保留率，但产生的模拟记忆量可能不同。
    下方表格会将每个 FSRS 点与测试网格中模拟记忆量不低于它且耗时最低的 RWKV 点进行匹配。
    负的节省值表示 RWKV 耗时更多；未匹配的目标会被排除。在运行存在噪声时，挑选耗时最低的点可能会使节省效果显得过于乐观。
deck-config-rwkv-comparison-no-memory-match = 没有在模拟记忆量上匹配的测试点。
# Button
deck-config-health-check-button = 检查健康状态
deck-config-study-classic = 经典视图
deck-config-study-classic-help = 在此配置文件的所有牌组中使用经典牌组选项布局。
deck-config-study-preview = 会话预览
deck-config-study-why-title = 为何是此顺序？
deck-config-study-preview-source = 预览卡片来源
deck-config-study-numbered = 示例 · 120 张新卡片
deck-config-study-steps-example = 示例 · 学习阶段
deck-config-study-preview-count =
    { $count ->
        [one] 当前队列中有 1 张卡片
       *[other] 当前队列中有 { $count } 张卡片
    }
deck-config-study-queued-reviews =
    { $count ->
        [one] 1 次复习
       *[other] { $count } 次复习
    }
deck-config-study-queued-new =
    { $count ->
        [one] 1 个新卡片名额
       *[other] { $count } 个新卡片名额
    }
deck-config-study-queued-learning =
    { $count ->
        [one] 1 个学习阶段
       *[other] { $count } 个学习阶段
    }
deck-config-study-preview-empty = 当前设置下没有可学习的卡片。
deck-config-study-preview-loading = 正在构建预览…
deck-config-study-preview-failed = 无法加载会话预览。
deck-config-study-preview-unsaved = 预览采用你当前的编辑内容。作答卡片可能会改变顺序。
deck-config-study-preview-score-fallback = 此预览中 RWKV-Instant 评分不可用。
deck-config-study-example-scores = 此示例中的回忆率估算均为模拟数据。
deck-config-study-new = 新卡片
deck-config-study-suspended = 已暂停
deck-config-study-review = 复习
deck-config-study-same-day = 当日学习阶段
deck-config-study-carried = 跨日延续学习阶段
deck-config-study-held = 已推迟
deck-config-study-later = 稍后到期
deck-config-study-excluded = 已排除
deck-config-study-why-selection = 按「{ $order }」选取新卡片。
deck-config-study-why-gather = 第 { $rank } 张选中。
deck-config-study-deck-position = 牌组位置 { $position }。
deck-config-study-card-type = 卡片类型 { $number }。
deck-config-study-interval = 间隔 { $days } 天。
deck-config-study-why-field = { $field } = { $value }。
deck-config-study-missing-field = 空白或缺失
deck-config-study-why-new-order = 所选卡片遵循「{ $order }」。
deck-config-study-why-mix = 会话排布遵循「{ $order }」。
deck-config-study-why-after-reviews = 新卡片排在今日上限内的复习卡片之后，并使用各自独立的每日名额。
deck-config-study-why-review = 按「{ $order }」排序。
deck-config-study-due-today = 今日到期。
deck-config-study-overdue = 逾期 { $days } 天。
deck-config-study-due-in = { $days } 天后到期。
deck-config-study-review-due = 到期：{ $when }
deck-config-study-review-due-ignored = 到期（已忽略）：{ $when }
deck-config-study-when-today = 今日
deck-config-study-when-overdue = 逾期 { $days } 天
deck-config-study-when-in = { $days } 天后
deck-config-study-why-step-now = 已可进行下一学习阶段。
deck-config-study-why-step-later = 下一学习阶段在 { $minutes } 分钟后。
deck-config-study-why-suspended = 占用一个新卡片名额，作答后将取消暂停。
deck-config-study-why-limit = 超出今日剩余名额。
deck-config-study-why-new-limit = 超出今日新卡片上限。
deck-config-study-why-review-limit = 超出今日复习上限。
deck-config-study-why-shared-limit = 今日复习上限同时适用于新卡片。所有复习名额已用完或已在队列中。
deck-config-study-why-sibling = 同一笔记的另一张卡片今日优先显示。
deck-config-study-why-buried = 已搁置至下一学习日。
deck-config-study-why-excluded = 已暂停且不在当前选择范围内。
deck-config-study-why-not-selected = 不在当前复习选择范围内。
deck-config-study-why-minimum = 为满足 RWKV-Instant 复习下限而被选中。
deck-config-study-why-estimates = { $details }。
deck-config-study-rwkv-instant-recall = RWKV-Instant R { $percent }%
deck-config-study-rwkv-instant-unavailable = RWKV-Instant R 不可用
deck-config-study-rwkv-curve-recall = RWKV-Curve R { $percent }%
deck-config-study-fsrs-recall = FSRS-{ $version } R { $percent }%
deck-config-study-gap =
    { $count ->
        [one] 另有 { $count } 张卡片
       *[other] 另有 { $count } 张卡片
    }
deck-config-study-learning = 学习中
deck-config-study-reviews = 复习
deck-config-study-scheduling = 调度
deck-config-study-behavior = 学习行为
deck-config-study-new-limit = 每日新卡片数
deck-config-study-minimum = 复习下限
deck-config-study-maximum = 复习上限
deck-config-study-new-scope = 新卡片上限范围
deck-config-study-minimum-scope = 复习下限范围
deck-config-study-review-scope = 复习上限范围
deck-config-study-retention-scope = 期望记忆保留率范围
deck-config-study-pool = 待选卡片
deck-config-study-only-new = 仅新卡片
deck-config-study-mixed = 混合新卡片与已暂停卡片
deck-config-study-by = 选取依据
deck-config-study-position = 牌组中的位置
deck-config-study-retrievability = 估算回忆率（RWKV）
deck-config-study-direction = 排序方向
deck-config-study-ascending = 升序
deck-config-study-descending = 降序
deck-config-study-show-selected = 所选卡片展示顺序
deck-config-study-selection-order = 选取顺序
deck-config-study-type-then-selection = 先卡片类型，再选取顺序
deck-config-study-show-new = 显示新卡片
deck-config-study-insertion = 添加新卡片
deck-config-study-prioritize = 复习优先级
deck-config-study-carried-steps = 显示从前一日延续的学习阶段
deck-config-study-same-day-steps = 显示当日学习阶段
deck-config-study-when-due = 到期即显示
deck-config-study-relearn = 遗忘后使用学习阶段
deck-config-study-allow-steps = 允许学习与重学阶段在当日复习
deck-config-study-skip-steps = 在 FSRS/RWKV 下跳过学习与重学队列
deck-config-study-bury = 将同笔记卡片搁置至明天
deck-config-study-bury-new = 新卡片
deck-config-study-bury-review = 复习卡片
deck-config-study-bury-carried = 来自前一日的学习阶段
deck-config-study-week-load = 占正常一日复习量的比例
deck-config-study-week-guard = 请至少保留一天为 100%。
