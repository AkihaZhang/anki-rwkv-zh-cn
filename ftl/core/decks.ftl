# Shown beside a review count reduced by daily limits, including subdeck limits.
decks-review-limit-tooltip = 当前有 { $total } 张复习卡片到期。受每日复习上限限制，今日最多显示 { $count } 张。
# Shown beside an RWKV-Instant review count when the daily review limit allows more reviews today.
decks-rwkv-review-potential-tooltip =
    { $count ->
        [one] 根据 RWKV-Instant，当前有 { $count } 张复习到期。
       *[other] 根据 RWKV-Instant，当前有 { $count } 张复习到期。
    } 随着记忆保留率下降，更多卡片会陆续到期：你的每日复习上限今天最多允许 { $total } 张。
# Appended to the RWKV-Instant review potential tooltip when due reviews are held back for spacing.
decks-rwkv-review-waiting-tooltip =
    { $count ->
        [one] 另有 { $count } 张已到期，但正等待复习间隔。
       *[other] 另有 { $count } 张已到期，但正等待复习间隔。
    }
decks-rwkv = RWKV
decks-reschedule-with-rwkv-curve = 使用 RWKV-Curve 重新排程
decks-rwkv-count-unavailable-tooltip = RWKV 复习计数不可用。按到期日计数：{ $count }
decks-rwkv-reschedule-all-decks = 重新排程所有牌组
