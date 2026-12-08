# 2026-12-08 A股收盘复盘

状态：complete；抓取时间：2026-12-08T21:20:08.281669+08:00

采集范围：closing_snapshot；采集状态：complete；研究状态：available

## 已验证数据（仅指公开接口指定日期返回值，不代表审计或可成交）
{"mainboard_limit_up_count": 98, "mainboard_height": 4.0, "first_board_candidates": 85, "all_day_one_word_excluded": 2, "one_word_unknown": 0, "broken_count": 20, "limit_down_count": 4, "indices": [{"name": "上证指数", "symbol": "sh000001", "date": "2026-12-08T00:00:00.000", "open": 3600.1, "close": 3639.59, "high": 3644.41, "low": 3583.17, "amount": 463646977.0}, {"name": "深证成指", "symbol": "sz399001", "date": "2026-12-08T00:00:00.000", "open": 10590.28, "close": 10768.18, "high": 10823.07, "low": 10502.2, "amount": 581076290.0}, {"name": "创业板指", "symbol": "sz399006", "date": "2026-12-08T00:00:00.000", "open": 2298.33, "close": 2335.84, "high": 2361.26, "low": 2268.19, "amount": 158804374.0}, {"name": "中证2000", "symbol": "csi932000", "date": "2026-12-08T00:00:00.000", "close": 2582.83, "source": "中证指数官网", "index_code": "932000"}]}

## 估算值
{"market": {"up": 5235, "down": 312, "flat": 36, "turnover_yuan": 1568605511058.0, "records": 5583, "unknown_direction": 0, "unknown_amount": 0, "source": "新浪", "scope": "沪深北候选范围（以官方名单核验结果为准）", "note": "收盘后实时快照汇总；分页完整性和行情日期未获独立验证，可能含停牌平盘"}}

## 一进二
{"status": "observation_only", "denominator": 36, "promoted_count": 8, "broken_count": 0, "observation_rate": 0.2222222222222222, "verified_tradable_rate": null}

观察样本仅排除已知一字板，T字/短暂开板不保证成交。实际可交易晋级率与真实策略收益均缺失。

## 缺失数据

## 候选股价格覆盖
{"historical_available": 0, "historical_fetched": 0, "reused": 0, "missing_codes": [], "budget_seconds": 420, "note": "首板优先；历史价格为不复权日线，不能证明实际成交；实时快照仍为未独立核验估算"}

## 前两交易日首板后续跟踪
{"rows": 60, "prices_available": 60, "missing_archive_dates": [], "missing_price_codes": [], "budget_seconds": 300, "note": "按交易日追踪首板后第1/2个交易日，不推断成交或策略收益"}

## 市场交叉核验
{"trade_date": "2026-12-08", "status": "code_coverage_matched", "expected_count": 5583, "observed_count": 5583, "missing_codes": [], "unexpected_codes": [], "duplicate_codes": [], "unavailable_rosters": [], "exchanges": {"sh_main": {"expected": 1700, "observed": 1700, "missing_codes": []}, "sh_star": {"expected": 619, "observed": 619, "missing_codes": []}, "sz": {"expected": 2906, "observed": 2906, "missing_codes": []}, "bj": {"expected": 358, "observed": 358, "missing_codes": []}}, "all_market_verified": false, "note": "官方当前上市名单核对代码覆盖，不独立证明每只行情日期/收盘时点；停牌仍应保留且不能把缺失当平盘", "szse_turnover_check": {"status": "within_tolerance", "date_basis": "官方接口请求日期；返回表无独立日期列", "tolerance": 0.005, "official_yuan": 815630781200.66, "snapshot_yuan": 814559864694.0, "relative_difference": 0.0013129917743952447}, "initial_missing_codes": ["689009"], "daily_supplement_codes": ["689009"], "archived_roster_sources": {}}

主观题材三问及新鲜度均待人工证据与评分；总分限制0–15。收益字段待验证买入与第三交易日行情后补充。

## 接口状态
- calendar: ok，行数=8797
- limit_up: ok，行数=108
- yesterday_pool: ok，行数=51
- broken: ok，行数=25
- limit_down: ok，行数=4
- spot: error，行数=None
- spot_fallback: ok，行数=5582
- official_roster_sh_main: ok，行数=1700
- official_roster_sh_star: ok，行数=619
- official_roster_sz: error，行数=None
- official_roster_sz_retry1: ok，行数=2906
- official_roster_bj: ok，行数=358
- official_szse_summary: ok，行数=14
- market_quote_689009: ok，行数=1
- price_000062: ok，行数=1
- price_000066: ok，行数=1
- price_000417: ok，行数=1
- price_000521: ok，行数=1
- price_000628: ok，行数=1
- price_000711: ok，行数=1
- price_000721: ok，行数=1
- price_000786: ok，行数=1
- price_000890: ok，行数=1
- price_001306: ok，行数=1
- price_002026: ok，行数=1
- price_002042: ok，行数=1
- price_002076: ok，行数=1
- price_002086: ok，行数=1
- price_002161: ok，行数=1
- price_002172: ok，行数=1
- price_002173: ok，行数=1
- price_002195: ok，行数=1
- price_002298: ok，行数=1
- price_002372: ok，行数=1
- price_002568: ok，行数=1
- price_002578: ok，行数=1
- price_002713: ok，行数=1
- price_002855: ok，行数=1
- price_002868: ok，行数=1
- price_002889: ok，行数=1
- price_002900: ok，行数=1
- price_002959: ok，行数=1
- price_002990: ok，行数=1
- price_003005: ok，行数=1
- price_003010: ok，行数=1
- price_600059: ok，行数=1
- price_600120: ok，行数=1
- price_600156: ok，行数=1
- price_600171: ok，行数=1
- price_600235: ok，行数=1
- price_600280: ok，行数=1
- price_600356: ok，行数=1
- price_600371: ok，行数=1
- price_600410: ok，行数=1
- price_600571: ok，行数=1
- price_600839: ok，行数=1
- price_600895: ok，行数=1
- price_600983: ok，行数=1
- price_601579: ok，行数=1
- price_601778: ok，行数=1
- price_603038: ok，行数=1
- price_603040: ok，行数=1
- price_603080: ok，行数=1
- price_603112: ok，行数=1
- price_603118: ok，行数=1
- price_603273: ok，行数=1
- price_603610: ok，行数=1
- price_603708: ok，行数=1
- price_603737: ok，行数=1
- price_603838: ok，行数=1
- price_603919: ok，行数=1
- price_603983: ok，行数=1
- price_605018: ok，行数=1
- price_605338: ok，行数=1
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
