# 2026-12-09 A股收盘复盘

状态：complete；抓取时间：2026-12-17T13:59:01.756172+08:00

采集范围：closing_snapshot；采集状态：complete；研究状态：available

## 已验证数据（仅指公开接口指定日期返回值，不代表审计或可成交）
{"mainboard_limit_up_count": 49, "mainboard_height": 5.0, "first_board_candidates": 34, "all_day_one_word_excluded": 2, "one_word_unknown": 0, "broken_count": 20, "limit_down_count": 7, "indices": [{"name": "上证指数", "symbol": "sh000001", "date": "2026-12-09", "open": 3630.07, "close": 3635.07, "high": 3644.24, "low": 3613.72, "volume": 434697901, "amount": 685917037255.5}, {"name": "深证成指", "symbol": "sz399001", "date": "2026-12-09", "open": 10685.66, "close": 10667.45, "high": 10754.4, "low": 10603.3, "volume": 539646249, "amount": 735905180699.43}, {"name": "创业板指", "symbol": "sz399006", "date": "2026-12-09", "open": 2308.12, "close": 2304.29, "high": 2336.75, "low": 2289.77, "volume": 148970552, "amount": 324761255071.01}, {"name": "中证2000", "symbol": "csi932000", "date": "2026-12-09", "open": 2570.53, "close": 2554.6, "high": 2587.81, "low": 2529.71, "volume": 256170227, "amount": 292313929526.0}]}

## 估算值
{"market": {"up": 1024, "down": 4463, "flat": 96, "turnover_yuan": 1431253493540.0, "records": 5583, "unknown_direction": 0, "unknown_amount": 0, "source": "新浪", "scope": "沪深北候选范围（以官方名单核验结果为准）", "note": "收盘后实时快照汇总；分页完整性和行情日期未获独立验证，可能含停牌平盘"}}

## 一进二
{"status": "observation_only", "denominator": 83, "promoted_count": 8, "broken_count": 5, "observation_rate": 0.0963855421686747, "verified_tradable_rate": null}

观察样本仅排除已知一字板，T字/短暂开板不保证成交。实际可交易晋级率与真实策略收益均缺失。

## 缺失数据

## 候选股价格覆盖
{"historical_available": 0, "historical_fetched": 0, "reused": 0, "missing_codes": [], "budget_seconds": 420, "note": "首板优先；历史价格为不复权日线，不能证明实际成交；实时快照仍为未独立核验估算"}

## 前两交易日首板后续跟踪
{"rows": 122, "prices_available": 122, "missing_archive_dates": [], "missing_price_codes": [], "budget_seconds": 300, "note": "按交易日追踪首板后第1/2个交易日，不推断成交或策略收益"}

## 市场交叉核验
{"trade_date": "2026-12-09", "status": "code_coverage_matched", "expected_count": 5583, "observed_count": 5583, "missing_codes": [], "unexpected_codes": [], "duplicate_codes": [], "unavailable_rosters": [], "exchanges": {"sh_main": {"expected": 1700, "observed": 1700, "missing_codes": []}, "sh_star": {"expected": 619, "observed": 619, "missing_codes": []}, "sz": {"expected": 2906, "observed": 2906, "missing_codes": []}, "bj": {"expected": 358, "observed": 358, "missing_codes": []}}, "all_market_verified": false, "note": "官方当前上市名单核对代码覆盖，不独立证明每只行情日期/收盘时点；停牌仍应保留且不能把缺失当平盘", "szse_turnover_check": {"status": "within_tolerance", "date_basis": "官方接口请求日期；返回表无独立日期列", "tolerance": 0.005, "official_yuan": 737105781140.3201, "snapshot_yuan": 735878767763.0, "relative_difference": 0.0016646367573211129}, "initial_missing_codes": [], "daily_supplement_codes": [], "archived_roster_sources": {"sh_main": "20261209T175808499100+0800/raw/official_roster_sh_main.json", "sh_star": "20261209T175808499100+0800/raw/official_roster_sh_star.json", "sz": "20261209T175808499100+0800/raw/official_roster_sz_retry1.json", "bj": "20261209T175808499100+0800/raw/official_roster_bj.json"}}

主观题材三问及新鲜度均待人工证据与评分；总分限制0–15。收益字段待验证买入与第三交易日行情后补充。

## 接口状态
- calendar: ok，行数=8797
- limit_up: ok，行数=53
- yesterday_pool: ok，行数=108
- broken: ok，行数=21
- limit_down: ok，行数=7
- official_szse_summary: error，行数=None
- official_szse_summary_retry: ok，行数=14
- price_605338: ok，行数=1
- price_605388: ok，行数=1
- index_sh000001: ok，行数=1
- index_sz399001: ok，行数=1
- index_sz399006: ok，行数=1
- index_csi932000: ok，行数=1
