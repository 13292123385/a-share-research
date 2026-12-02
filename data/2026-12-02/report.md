# 2026-12-02 A股收盘复盘

状态：partial；抓取时间：2026-12-02T21:25:37.200643+08:00

采集范围：closing_snapshot；采集状态：partial；研究状态：limited

## 已验证数据（仅指公开接口指定日期返回值，不代表审计或可成交）
{"mainboard_limit_up_count": 73, "mainboard_height": 6.0, "first_board_candidates": 61, "all_day_one_word_excluded": 5, "one_word_unknown": 0, "broken_count": 26, "limit_down_count": null, "indices": [{"name": "上证指数", "symbol": "sh000001", "date": "2026-12-02T00:00:00.000", "open": 3655.25, "close": 3667.76, "high": 3682.58, "low": 3649.23, "amount": 478782352.0}, {"name": "深证成指", "symbol": "sz399001", "date": "2026-12-02T00:00:00.000", "open": 11046.89, "close": 11062.43, "high": 11140.06, "low": 10946.99, "amount": 621285886.0}, {"name": "创业板指", "symbol": "sz399006", "date": "2026-12-02T00:00:00.000", "open": 2485.8, "close": 2484.3, "high": 2513.28, "low": 2448.14, "amount": 195862199.0}, {"name": "中证2000", "symbol": "csi932000", "date": "2026-12-02T00:00:00.000", "close": 2652.07, "source": "中证指数官网", "index_code": "932000"}]}

## 估算值
{"market": {"up": 3803, "down": 1598, "flat": 181, "turnover_yuan": 1834865327686.0, "records": 5582, "unknown_direction": 0, "unknown_amount": 0, "source": "新浪", "scope": "沪深北候选范围（以官方名单核验结果为准）", "note": "收盘后实时快照汇总；分页完整性和行情日期未获独立验证，可能含停牌平盘"}}

## 一进二
{"status": "observation_only", "denominator": 39, "promoted_count": 6, "broken_count": 2, "observation_rate": 0.15384615384615385, "verified_tradable_rate": null}

观察样本仅排除已知一字板，T字/短暂开板不保证成交。实际可交易晋级率与真实策略收益均缺失。

## 缺失数据
- limit_down:empty_unverified

## 候选股价格覆盖
{"historical_available": 0, "historical_fetched": 0, "reused": 0, "missing_codes": [], "budget_seconds": 420, "note": "首板优先；历史价格为不复权日线，不能证明实际成交；实时快照仍为未独立核验估算"}

## 前两交易日首板后续跟踪
{"rows": 99, "prices_available": 99, "missing_archive_dates": [], "missing_price_codes": [], "budget_seconds": 300, "note": "按交易日追踪首板后第1/2个交易日，不推断成交或策略收益"}

## 市场交叉核验
{"trade_date": "2026-12-02", "status": "code_coverage_matched", "expected_count": 5582, "observed_count": 5582, "missing_codes": [], "unexpected_codes": [], "duplicate_codes": [], "unavailable_rosters": [], "exchanges": {"sh_main": {"expected": 1700, "observed": 1700, "missing_codes": []}, "sh_star": {"expected": 620, "observed": 620, "missing_codes": []}, "sz": {"expected": 2905, "observed": 2905, "missing_codes": []}, "bj": {"expected": 357, "observed": 357, "missing_codes": []}}, "all_market_verified": false, "note": "官方当前上市名单核对代码覆盖，不独立证明每只行情日期/收盘时点；停牌仍应保留且不能把缺失当平盘", "szse_turnover_check": {"status": "within_tolerance", "date_basis": "官方接口请求日期；返回表无独立日期列", "tolerance": 0.005, "official_yuan": 983669339540.75, "snapshot_yuan": 982786799252.0, "relative_difference": 0.0008971920271115042}, "initial_missing_codes": [], "daily_supplement_codes": [], "archived_roster_sources": {"sh_main": "20261202T205303661771+0800/raw/official_roster_sh_main.json", "sh_star": "20261202T205303661771+0800/raw/official_roster_sh_star.json", "sz": "20261202T205303661771+0800/raw/official_roster_sz_retry1.json", "bj": "20261202T205303661771+0800/raw/official_roster_bj.json"}}

主观题材三问及新鲜度均待人工证据与评分；总分限制0–15。收益字段待验证买入与第三交易日行情后补充。

## 接口状态
- calendar: ok，行数=8797
- limit_up: ok，行数=85
- yesterday_pool: ok，行数=65
- broken: ok，行数=29
- limit_down: empty_unverified，行数=0
- official_szse_summary: error，行数=None
- official_szse_summary_retry: ok，行数=14
- price_600505: ok，行数=1
- price_600525: ok，行数=1
- price_600545: ok，行数=1
- price_600560: ok，行数=1
- price_600699: ok，行数=1
- price_600715: ok，行数=1
- price_600738: ok，行数=1
- price_600743: ok，行数=1
- price_600980: ok，行数=1
- price_601595: ok，行数=1
- price_601908: ok，行数=1
- price_603007: ok，行数=1
- price_603067: ok，行数=1
- price_603072: ok，行数=1
- price_603105: ok，行数=1
- price_603179: ok，行数=1
- price_603226: ok，行数=1
- price_603232: ok，行数=1
- price_603286: ok，行数=1
- price_603435: ok，行数=1
- price_603500: ok，行数=1
- price_603516: ok，行数=1
- price_603686: ok，行数=1
- price_603711: ok，行数=1
- price_603728: ok，行数=1
- price_603809: ok，行数=1
- price_603880: ok，行数=1
- price_605003: ok，行数=1
- price_605018: ok，行数=1
- price_605033: ok，行数=1
- price_605133: ok，行数=1
- price_605287: ok，行数=1
- price_605288: ok，行数=1
- price_605378: ok，行数=1
- index_sh000001: error，行数=None
- index_retry_sh000001: error，行数=None
- index_fallback_sh000001: ok，行数=1
- index_sz399001: error，行数=None
- index_retry_sz399001: error，行数=None
- index_fallback_sz399001: ok，行数=1
- index_sz399006: error，行数=None
- index_retry_sz399006: error，行数=None
- index_fallback_sz399006: ok，行数=1
- index_csi932000: error，行数=None
- index_retry_csi932000: error，行数=None
- index_official_csi932000: ok，行数=1
