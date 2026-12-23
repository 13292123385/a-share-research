# 2026-12-23 A股收盘复盘

状态：complete_with_limitations；抓取时间：2026-12-23T18:13:39.083837+08:00

采集范围：closing_snapshot；采集状态：complete；研究状态：limited

## 已验证数据（仅指公开接口指定日期返回值，不代表审计或可成交）
{"mainboard_limit_up_count": 30, "mainboard_height": 5.0, "first_board_candidates": 25, "all_day_one_word_excluded": 2, "one_word_unknown": 0, "broken_count": 17, "limit_down_count": 24, "indices": [{"name": "上证指数", "symbol": "sh000001", "date": "2026-12-23T00:00:00.000", "open": 3592.74, "close": 3578.63, "high": 3606.91, "low": 3568.37, "amount": 395535632.0}, {"name": "深证成指", "symbol": "sz399001", "date": "2026-12-23T00:00:00.000", "open": 10608.56, "close": 10437.29, "high": 10637.39, "low": 10415.49, "amount": 522800972.0}, {"name": "创业板指", "symbol": "sz399006", "date": "2026-12-23T00:00:00.000", "open": 2286.33, "close": 2227.33, "high": 2290.3, "low": 2222.1, "amount": 142916358.0}, {"name": "中证2000", "symbol": "csi932000", "date": "2026-12-23T00:00:00.000", "close": 2544.26, "source": "中证指数官网", "index_code": "932000"}]}

## 估算值
{"market": {"up": 717, "down": 4815, "flat": 52, "turnover_yuan": 1319017929456.0, "records": 5584, "unknown_direction": 0, "unknown_amount": 0, "source": "新浪", "scope": "沪深北候选范围（以官方名单核验结果为准）", "note": "收盘后实时快照汇总；分页完整性和行情日期未获独立验证，可能含停牌平盘"}}

## 一进二
{"status": "observation_only", "denominator": 19, "promoted_count": 4, "broken_count": 4, "observation_rate": 0.21052631578947367, "verified_tradable_rate": null}

观察样本仅排除已知一字板，T字/短暂开板不保证成交。实际可交易晋级率与真实策略收益均缺失。

## 缺失数据
- 首板后续跟踪存在历史名单或价格缺失，详见followup

## 候选股价格覆盖
{"historical_available": 0, "historical_fetched": 0, "reused": 0, "missing_codes": [], "budget_seconds": 420, "note": "首板优先；历史价格为不复权日线，不能证明实际成交；实时快照仍为未独立核验估算"}

## 前两交易日首板后续跟踪
{"rows": 83, "prices_available": 68, "missing_archive_dates": [], "missing_price_codes": ["603696", "603712", "603719", "603755", "603777", "603895", "603926", "603955", "603956", "605118", "605186", "605289", "605398", "605488", "605577"], "budget_seconds": 300, "note": "按交易日追踪首板后第1/2个交易日，不推断成交或策略收益"}

## 市场交叉核验
{"trade_date": "2026-12-23", "status": "code_coverage_matched", "expected_count": 5584, "observed_count": 5584, "missing_codes": [], "unexpected_codes": [], "duplicate_codes": [], "unavailable_rosters": [], "exchanges": {"sh_main": {"expected": 1700, "observed": 1700, "missing_codes": []}, "sh_star": {"expected": 618, "observed": 618, "missing_codes": []}, "sz": {"expected": 2906, "observed": 2906, "missing_codes": []}, "bj": {"expected": 360, "observed": 360, "missing_codes": []}}, "all_market_verified": false, "note": "官方当前上市名单核对代码覆盖，不独立证明每只行情日期/收盘时点；停牌仍应保留且不能把缺失当平盘", "szse_turnover_check": {"status": "within_tolerance", "date_basis": "官方接口请求日期；返回表无独立日期列", "tolerance": 0.005, "official_yuan": 720357279431.3201, "snapshot_yuan": 719462217709.0, "relative_difference": 0.0012425247136069301}, "initial_missing_codes": ["689009"], "daily_supplement_codes": ["689009"], "archived_roster_sources": {}}

主观题材三问及新鲜度均待人工证据与评分；总分限制0–15。收益字段待验证买入与第三交易日行情后补充。

## 接口状态
- calendar: ok，行数=8797
- limit_up: ok，行数=32
- yesterday_pool: ok，行数=31
- broken: ok，行数=18
- limit_down: ok，行数=24
- spot: error，行数=None
- spot_fallback: ok，行数=5583
- official_roster_sh_main: ok，行数=1700
- official_roster_sh_star: ok，行数=618
- official_roster_sz: error，行数=None
- official_roster_sz_retry1: ok，行数=2906
- official_roster_bj: ok，行数=360
- official_szse_summary: ok，行数=14
- market_quote_689009: ok，行数=1
- price_000058: ok，行数=1
- price_000066: ok，行数=1
- price_000525: ok，行数=1
- price_000555: ok，行数=1
- price_000736: ok，行数=1
- price_000795: ok，行数=1
- price_000908: ok，行数=1
- price_000985: ok，行数=1
- price_001220: ok，行数=1
- price_001311: ok，行数=1
- price_001325: ok，行数=1
- price_001326: ok，行数=1
- price_002021: ok，行数=1
- price_002076: ok，行数=1
- price_002099: ok，行数=1
- price_002101: ok，行数=1
- price_002104: ok，行数=1
- price_002131: ok，行数=1
- price_002139: ok，行数=1
- price_002212: ok，行数=1
- price_002238: ok，行数=1
- price_002317: ok，行数=1
- price_002366: ok，行数=1
- price_002406: ok，行数=1
- price_002432: ok，行数=1
- price_002439: ok，行数=1
- price_002482: ok，行数=1
- price_002491: ok，行数=1
- price_002506: ok，行数=1
- price_002530: ok，行数=1
- price_002642: ok，行数=1
- price_002662: ok，行数=1
- price_002878: ok，行数=1
- price_002903: ok，行数=1
- price_002912: ok，行数=1
- price_002918: ok，行数=1
- price_002987: ok，行数=1
- price_003004: ok，行数=1
- price_003026: ok，行数=1
- price_003029: ok，行数=1
- price_600165: ok，行数=1
- price_600234: ok，行数=1
- price_600391: ok，行数=1
- price_600446: ok，行数=1
- price_600536: ok，行数=1
- price_600571: ok，行数=1
- price_600611: ok，行数=1
- price_600650: ok，行数=1
- price_600797: ok，行数=1
- price_600996: ok，行数=1
- price_601360: ok，行数=1
- price_601595: ok，行数=1
- price_603039: ok，行数=1
- price_603051: ok，行数=1
- price_603069: ok，行数=1
- price_603080: ok，行数=1
- price_603108: ok，行数=1
- price_603119: ok，行数=1
- price_603135: ok，行数=1
- price_603171: ok，行数=1
- price_603178: ok，行数=1
- price_603196: ok，行数=1
- price_603221: ok，行数=1
- price_603232: ok，行数=1
- price_603293: ok，行数=1
- price_603352: ok，行数=1
- price_603395: ok，行数=1
- price_603677: ok，行数=1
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
