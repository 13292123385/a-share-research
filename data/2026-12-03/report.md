# 2026-12-03 A股收盘复盘

状态：complete；抓取时间：2026-12-03T23:51:57.812322+08:00

采集范围：closing_snapshot；采集状态：complete；研究状态：available

## 已验证数据（仅指公开接口指定日期返回值，不代表审计或可成交）
{"mainboard_limit_up_count": 74, "mainboard_height": 6.0, "first_board_candidates": 61, "all_day_one_word_excluded": 5, "one_word_unknown": 0, "broken_count": 23, "limit_down_count": 15, "indices": [{"name": "上证指数", "symbol": "sh000001", "date": "2026-12-03T00:00:00.000", "open": 3657.99, "close": 3664.02, "high": 3673.76, "low": 3649.47, "amount": 442983642.0}, {"name": "深证成指", "symbol": "sz399001", "date": "2026-12-03T00:00:00.000", "open": 11010.16, "close": 11035.2, "high": 11145.64, "low": 10996.98, "amount": 604039835.0}, {"name": "创业板指", "symbol": "sz399006", "date": "2026-12-03T00:00:00.000", "open": 2464.46, "close": 2464.51, "high": 2503.83, "low": 2455.04, "amount": 183358086.0}, {"name": "中证2000", "symbol": "csi932000", "date": "2026-12-03T00:00:00.000", "close": 2658.72, "source": "中证指数官网", "index_code": "932000"}]}

## 估算值
{"market": {"up": 3534, "down": 1866, "flat": 183, "turnover_yuan": 1644281515868.0, "records": 5583, "unknown_direction": 0, "unknown_amount": 0, "source": "新浪", "scope": "沪深北候选范围（以官方名单核验结果为准）", "note": "收盘后实时快照汇总；分页完整性和行情日期未获独立验证，可能含停牌平盘"}}

## 一进二
{"status": "observation_only", "denominator": 57, "promoted_count": 8, "broken_count": 3, "observation_rate": 0.14035087719298245, "verified_tradable_rate": null}

观察样本仅排除已知一字板，T字/短暂开板不保证成交。实际可交易晋级率与真实策略收益均缺失。

## 缺失数据

## 候选股价格覆盖
{"historical_available": 0, "historical_fetched": 0, "reused": 0, "missing_codes": [], "budget_seconds": 420, "note": "首板优先；历史价格为不复权日线，不能证明实际成交；实时快照仍为未独立核验估算"}

## 前两交易日首板后续跟踪
{"rows": 101, "prices_available": 101, "missing_archive_dates": [], "missing_price_codes": [], "budget_seconds": 300, "note": "按交易日追踪首板后第1/2个交易日，不推断成交或策略收益"}

## 市场交叉核验
{"trade_date": "2026-12-03", "status": "code_coverage_matched", "expected_count": 5583, "observed_count": 5583, "missing_codes": [], "unexpected_codes": [], "duplicate_codes": [], "unavailable_rosters": [], "exchanges": {"sh_main": {"expected": 1700, "observed": 1700, "missing_codes": []}, "sh_star": {"expected": 620, "observed": 620, "missing_codes": []}, "sz": {"expected": 2905, "observed": 2905, "missing_codes": []}, "bj": {"expected": 358, "observed": 358, "missing_codes": []}}, "all_market_verified": false, "note": "官方当前上市名单核对代码覆盖，不独立证明每只行情日期/收盘时点；停牌仍应保留且不能把缺失当平盘", "szse_turnover_check": {"status": "within_tolerance", "date_basis": "官方接口请求日期；返回表无独立日期列", "tolerance": 0.005, "official_yuan": 901145797403.87, "snapshot_yuan": 899522860634.0, "relative_difference": 0.0018009702475953924}, "initial_missing_codes": [], "daily_supplement_codes": [], "archived_roster_sources": {"sh_main": "20261203T165003139150+0800/raw/official_roster_sh_main.json", "sh_star": "20261203T165003139150+0800/raw/official_roster_sh_star.json", "sz": "20261203T165003139150+0800/raw/official_roster_sz_retry1.json", "bj": "20261203T165003139150+0800/raw/official_roster_bj.json"}}

主观题材三问及新鲜度均待人工证据与评分；总分限制0–15。收益字段待验证买入与第三交易日行情后补充。

## 接口状态
- calendar: ok，行数=8797
- limit_up: ok，行数=88
- yesterday_pool: ok，行数=85
- broken: ok，行数=27
- limit_down: ok，行数=15
- official_szse_summary: error，行数=None
- official_szse_summary_retry: ok，行数=14
- price_000002: ok，行数=1
- price_000034: ok，行数=1
- price_000062: ok，行数=1
- price_000504: ok，行数=1
- price_000518: ok，行数=1
- price_000721: ok，行数=1
- price_000860: ok，行数=1
- price_000925: ok，行数=1
- price_000995: ok，行数=1
- price_002165: ok，行数=1
- price_002331: ok，行数=1
- price_002457: ok，行数=1
- price_002565: ok，行数=1
- price_002642: ok，行数=1
- price_002792: ok，行数=1
- price_002889: ok，行数=1
- price_002930: ok，行数=1
- price_002947: ok，行数=1
- price_600111: ok，行数=1
- price_600366: ok，行数=1
- price_600601: ok，行数=1
- price_600605: ok，行数=1
- price_600611: ok，行数=1
- price_600728: ok，行数=1
- price_600738: ok，行数=1
- price_600743: ok，行数=1
- price_600839: ok，行数=1
- price_600892: ok，行数=1
- price_600980: ok，行数=1
- price_601869: ok，行数=1
- price_603011: ok，行数=1
- price_603051: ok，行数=1
- price_603067: ok，行数=1
- price_603072: ok，行数=1
- price_603080: ok，行数=1
- price_603097: ok，行数=1
- price_603109: ok，行数=1
- price_603206: ok，行数=1
- price_603232: ok，行数=1
- price_603270: ok，行数=1
- price_603366: ok，行数=1
- price_603386: ok，行数=1
- price_603496: ok，行数=1
- price_603583: ok，行数=1
- price_603595: ok，行数=1
- price_603687: ok，行数=1
- price_603706: ok，行数=1
- price_603708: ok，行数=1
- price_603711: ok，行数=1
- price_603880: ok，行数=1
- price_603881: ok，行数=1
- price_603887: ok，行数=1
- price_603958: ok，行数=1
- price_605003: ok，行数=1
- price_605033: ok，行数=1
- price_605128: ok，行数=1
- price_605378: ok，行数=1
- price_605580: ok，行数=1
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
