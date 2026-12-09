# 2026-12-09 A股收盘复盘

状态：complete_with_limitations；抓取时间：2026-12-09T21:19:23.783681+08:00

采集范围：closing_snapshot；采集状态：complete；研究状态：limited

## 已验证数据（仅指公开接口指定日期返回值，不代表审计或可成交）
{"mainboard_limit_up_count": 49, "mainboard_height": 5.0, "first_board_candidates": 34, "all_day_one_word_excluded": 2, "one_word_unknown": 0, "broken_count": 20, "limit_down_count": 7, "indices": [{"name": "上证指数", "symbol": "sh000001", "date": "2026-12-09T00:00:00.000", "open": 3630.07, "close": 3635.07, "high": 3644.24, "low": 3613.72, "amount": 434697901.0}, {"name": "深证成指", "symbol": "sz399001", "date": "2026-12-09T00:00:00.000", "open": 10685.66, "close": 10667.45, "high": 10754.4, "low": 10603.3, "amount": 539646249.0}, {"name": "创业板指", "symbol": "sz399006", "date": "2026-12-09T00:00:00.000", "open": 2308.12, "close": 2304.29, "high": 2336.75, "low": 2289.77, "amount": 140637795.0}, {"name": "中证2000", "symbol": "csi932000", "date": "2026-12-09T00:00:00.000", "close": 2554.6, "source": "中证指数官网", "index_code": "932000"}]}

## 估算值
{"market": {"up": 1024, "down": 4463, "flat": 96, "turnover_yuan": 1431253493540.0, "records": 5583, "unknown_direction": 0, "unknown_amount": 0, "source": "新浪", "scope": "沪深北候选范围（以官方名单核验结果为准）", "note": "收盘后实时快照汇总；分页完整性和行情日期未获独立验证，可能含停牌平盘"}}

## 一进二
{"status": "observation_only", "denominator": 83, "promoted_count": 8, "broken_count": 5, "observation_rate": 0.0963855421686747, "verified_tradable_rate": null}

观察样本仅排除已知一字板，T字/短暂开板不保证成交。实际可交易晋级率与真实策略收益均缺失。

## 缺失数据
- 首板后续跟踪存在历史名单或价格缺失，详见followup

## 候选股价格覆盖
{"historical_available": 0, "historical_fetched": 0, "reused": 0, "missing_codes": [], "budget_seconds": 420, "note": "首板优先；历史价格为不复权日线，不能证明实际成交；实时快照仍为未独立核验估算"}

## 前两交易日首板后续跟踪
{"rows": 122, "prices_available": 120, "missing_archive_dates": [], "missing_price_codes": ["605338", "605388"], "budget_seconds": 300, "note": "按交易日追踪首板后第1/2个交易日，不推断成交或策略收益"}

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
- price_002843: ok，行数=1
- price_002849: ok，行数=1
- price_002868: ok，行数=1
- price_002897: ok，行数=1
- price_002899: ok，行数=1
- price_002900: ok，行数=1
- price_002955: ok，行数=1
- price_002990: ok，行数=1
- price_002997: ok，行数=1
- price_003005: ok，行数=1
- price_003010: ok，行数=1
- price_600059: ok，行数=1
- price_600162: ok，行数=1
- price_600173: ok，行数=1
- price_600235: ok，行数=1
- price_600255: ok，行数=1
- price_600280: ok，行数=1
- price_600343: ok，行数=1
- price_600356: ok，行数=1
- price_600360: ok，行数=1
- price_600391: ok，行数=1
- price_600418: ok，行数=1
- price_600460: ok，行数=1
- price_600467: ok，行数=1
- price_600505: ok，行数=1
- price_600510: ok，行数=1
- price_600592: ok，行数=1
- price_600664: ok，行数=1
- price_600708: ok，行数=1
- price_600712: ok，行数=1
- price_600835: ok，行数=1
- price_600838: ok，行数=1
- price_600879: ok，行数=1
- price_600983: ok，行数=1
- price_600990: ok，行数=1
- price_601579: ok，行数=1
- price_601778: ok，行数=1
- price_603001: ok，行数=1
- price_603009: ok，行数=1
- price_603011: ok，行数=1
- price_603036: ok，行数=1
- price_603040: ok，行数=1
- price_603051: ok，行数=1
- price_603068: ok，行数=1
- price_603080: ok，行数=1
- price_603098: ok，行数=1
- price_603112: ok，行数=1
- price_603118: ok，行数=1
- price_603169: ok，行数=1
- price_603178: ok，行数=1
- price_603270: ok，行数=1
- price_603273: ok，行数=1
- price_603316: ok，行数=1
- price_603360: ok，行数=1
- price_603396: ok，行数=1
- price_603466: ok，行数=1
- price_603610: ok，行数=1
- price_603663: ok，行数=1
- price_603708: ok，行数=1
- price_603737: ok，行数=1
- price_603803: ok，行数=1
- price_603893: ok，行数=1
- price_603897: ok，行数=1
- price_603978: ok，行数=1
- price_603983: ok，行数=1
- price_603990: ok，行数=1
- price_605122: ok，行数=1
- price_605179: ok，行数=1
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
