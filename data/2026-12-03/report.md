# 2026-12-03 A股收盘复盘

状态：partial；抓取时间：2026-12-03T16:50:03.139150+08:00

采集范围：closing_snapshot；采集状态：partial；研究状态：limited

## 已验证数据（仅指公开接口指定日期返回值，不代表审计或可成交）
{"mainboard_limit_up_count": 74, "mainboard_height": 6.0, "first_board_candidates": 61, "all_day_one_word_excluded": 5, "one_word_unknown": 0, "broken_count": 23, "limit_down_count": 15, "indices": [{"name": "上证指数", "symbol": "sh000001", "date": "2026-12-03T00:00:00.000", "open": 3657.99, "close": 3664.02, "high": 3673.76, "low": 3649.47, "amount": 442983642.0}, {"name": "深证成指", "symbol": "sz399001", "date": "2026-12-03T00:00:00.000", "open": 11010.16, "close": 11035.2, "high": 11145.64, "low": 10996.98, "amount": 604039835.0}, {"name": "创业板指", "symbol": "sz399006", "date": "2026-12-03T00:00:00.000", "open": 2464.46, "close": 2464.51, "high": 2503.83, "low": 2455.04, "amount": 183358086.0}]}

## 估算值
{"market": {"up": 3534, "down": 1866, "flat": 183, "turnover_yuan": 1644281515868.0, "records": 5583, "unknown_direction": 0, "unknown_amount": 0, "source": "新浪", "scope": "沪深北候选范围（以官方名单核验结果为准）", "note": "收盘后实时快照汇总；分页完整性和行情日期未获独立验证，可能含停牌平盘"}}

## 一进二
{"status": "observation_only", "denominator": 57, "promoted_count": 8, "broken_count": 3, "observation_rate": 0.14035087719298245, "verified_tradable_rate": null}

观察样本仅排除已知一字板，T字/短暂开板不保证成交。实际可交易晋级率与真实策略收益均缺失。

## 缺失数据
- 首板后续跟踪存在历史名单或价格缺失，详见followup
- 中证2000指定日期收盘值

## 候选股价格覆盖
{"historical_available": 0, "historical_fetched": 0, "reused": 0, "missing_codes": [], "budget_seconds": 420, "note": "首板优先；历史价格为不复权日线，不能证明实际成交；实时快照仍为未独立核验估算"}

## 前两交易日首板后续跟踪
{"rows": 101, "prices_available": 43, "missing_archive_dates": [], "missing_price_codes": ["000002", "000034", "000062", "000504", "000518", "000721", "000860", "000925", "000995", "002165", "002331", "002457", "002565", "002642", "002792", "002889", "002930", "002947", "600111", "600366", "600601", "600605", "600611", "600728", "600738", "600743", "600839", "600892", "600980", "601869", "603011", "603051", "603067", "603072", "603080", "603097", "603109", "603206", "603232", "603270", "603366", "603386", "603496", "603583", "603595", "603687", "603706", "603708", "603711", "603880", "603881", "603887", "603958", "605003", "605033", "605128", "605378", "605580"], "budget_seconds": 300, "note": "按交易日追踪首板后第1/2个交易日，不推断成交或策略收益"}

## 市场交叉核验
{"trade_date": "2026-12-03", "status": "code_coverage_matched", "expected_count": 5583, "observed_count": 5583, "missing_codes": [], "unexpected_codes": [], "duplicate_codes": [], "unavailable_rosters": [], "exchanges": {"sh_main": {"expected": 1700, "observed": 1700, "missing_codes": []}, "sh_star": {"expected": 620, "observed": 620, "missing_codes": []}, "sz": {"expected": 2905, "observed": 2905, "missing_codes": []}, "bj": {"expected": 358, "observed": 358, "missing_codes": []}}, "all_market_verified": false, "note": "官方当前上市名单核对代码覆盖，不独立证明每只行情日期/收盘时点；停牌仍应保留且不能把缺失当平盘", "szse_turnover_check": {"status": "within_tolerance", "date_basis": "官方接口请求日期；返回表无独立日期列", "tolerance": 0.005, "official_yuan": 901145797403.87, "snapshot_yuan": 899522860634.0, "relative_difference": 0.0018009702475953924}, "initial_missing_codes": ["689009"], "daily_supplement_codes": ["689009"], "archived_roster_sources": {}}

主观题材三问及新鲜度均待人工证据与评分；总分限制0–15。收益字段待验证买入与第三交易日行情后补充。

## 接口状态
- calendar: ok，行数=8797
- limit_up: ok，行数=88
- yesterday_pool: ok，行数=85
- broken: ok，行数=27
- limit_down: ok，行数=15
- spot: error，行数=None
- spot_fallback: ok，行数=5582
- official_roster_sh_main: ok，行数=1700
- official_roster_sh_star: ok，行数=620
- official_roster_sz: error，行数=None
- official_roster_sz_retry1: ok，行数=2905
- official_roster_bj: ok，行数=358
- official_szse_summary: ok，行数=14
- market_quote_689009: ok，行数=1
- price_000002: empty_unverified，行数=0
- price_000034: empty_unverified，行数=0
- price_000062: empty_unverified，行数=0
- price_000409: ok，行数=1
- price_000504: empty_unverified，行数=0
- price_000518: empty_unverified，行数=0
- price_000525: ok，行数=1
- price_000536: ok，行数=1
- price_000544: ok，行数=1
- price_000682: ok，行数=1
- price_000711: ok，行数=1
- price_000721: empty_unverified，行数=0
- price_000823: ok，行数=1
- price_000831: ok，行数=1
- price_000860: empty_unverified，行数=0
- price_000925: empty_unverified，行数=0
- price_000988: ok，行数=1
- price_000993: ok，行数=1
- price_000995: empty_unverified，行数=0
- price_001233: ok，行数=1
- price_001268: ok，行数=1
- price_001318: ok，行数=1
- price_002026: ok，行数=1
- price_002065: ok，行数=1
- price_002076: ok，行数=1
- price_002086: ok，行数=1
- price_002105: ok，行数=1
- price_002165: empty_unverified，行数=0
- price_002166: ok，行数=1
- price_002183: ok，行数=1
- price_002265: ok，行数=1
- price_002331: empty_unverified，行数=0
- price_002388: ok，行数=1
- price_002436: ok，行数=1
- price_002439: ok，行数=1
- price_002443: ok，行数=1
- price_002457: empty_unverified，行数=0
- price_002527: ok，行数=1
- price_002565: empty_unverified，行数=0
- price_002585: ok，行数=1
- price_002642: empty_unverified，行数=0
- price_002724: ok，行数=1
- price_002742: ok，行数=1
- price_002767: ok，行数=1
- price_002792: empty_unverified，行数=0
- price_002868: ok，行数=1
- price_002889: empty_unverified，行数=0
- price_002900: ok，行数=1
- price_002930: empty_unverified，行数=0
- price_002943: ok，行数=1
- price_002947: empty_unverified，行数=0
- price_002968: ok，行数=1
- price_002992: ok，行数=1
- price_003007: ok，行数=1
- price_600111: empty_unverified，行数=0
- price_600130: ok，行数=1
- price_600198: ok，行数=1
- price_600259: ok，行数=1
- price_600366: empty_unverified，行数=0
- price_600392: ok，行数=1
- price_600410: ok，行数=1
- price_600505: ok，行数=1
- price_600510: ok，行数=1
- price_600601: empty_unverified，行数=0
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
- index_official_csi932000: error，行数=None
