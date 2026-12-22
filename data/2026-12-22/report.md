# 2026-12-22 A股收盘复盘

状态：complete_with_limitations；抓取时间：2026-12-22T21:14:30.563042+08:00

采集范围：closing_snapshot；采集状态：complete；研究状态：limited

## 已验证数据（仅指公开接口指定日期返回值，不代表审计或可成交）
{"mainboard_limit_up_count": 31, "mainboard_height": 4.0, "first_board_candidates": 19, "all_day_one_word_excluded": 2, "one_word_unknown": 1, "broken_count": 24, "limit_down_count": 22, "indices": [{"name": "上证指数", "symbol": "sh000001", "date": "2026-12-22T00:00:00.000", "open": 3620.39, "close": 3603.06, "high": 3627.82, "low": 3595.26, "amount": 409394689.0}, {"name": "深证成指", "symbol": "sz399001", "date": "2026-12-22T00:00:00.000", "open": 10810.58, "close": 10621.37, "high": 10871.72, "low": 10620.22, "amount": 539738464.0}, {"name": "创业板指", "symbol": "sz399006", "date": "2026-12-22T00:00:00.000", "open": 2360.03, "close": 2284.84, "high": 2380.04, "low": 2284.84, "amount": 153956179.0}, {"name": "中证2000", "symbol": "csi932000", "date": "2026-12-22T00:00:00.000", "close": 2607.88, "source": "中证指数官网", "index_code": "932000"}]}

## 估算值
{"market": {"up": 1081, "down": 4404, "flat": 98, "turnover_yuan": 1443168638035.0, "records": 5583, "unknown_direction": 0, "unknown_amount": 0, "source": "新浪", "scope": "沪深北候选范围（以官方名单核验结果为准）", "note": "收盘后实时快照汇总；分页完整性和行情日期未获独立验证，可能含停牌平盘"}}

## 一进二
{"status": "observation_only", "denominator": 63, "promoted_count": 8, "broken_count": 6, "observation_rate": 0.12698412698412698, "verified_tradable_rate": null}

观察样本仅排除已知一字板，T字/短暂开板不保证成交。实际可交易晋级率与真实策略收益均缺失。

## 缺失数据
- 首板后续跟踪存在历史名单或价格缺失，详见followup

## 候选股价格覆盖
{"historical_available": 0, "historical_fetched": 0, "reused": 0, "missing_codes": [], "budget_seconds": 420, "note": "首板优先；历史价格为不复权日线，不能证明实际成交；实时快照仍为未独立核验估算"}

## 前两交易日首板后续跟踪
{"rows": 100, "prices_available": 99, "missing_archive_dates": [], "missing_price_codes": ["603360"], "budget_seconds": 300, "note": "按交易日追踪首板后第1/2个交易日，不推断成交或策略收益"}

## 市场交叉核验
{"trade_date": "2026-12-22", "status": "code_coverage_matched", "expected_count": 5583, "observed_count": 5583, "missing_codes": [], "unexpected_codes": [], "duplicate_codes": [], "unavailable_rosters": [], "exchanges": {"sh_main": {"expected": 1700, "observed": 1700, "missing_codes": []}, "sh_star": {"expected": 618, "observed": 618, "missing_codes": []}, "sz": {"expected": 2905, "observed": 2905, "missing_codes": []}, "bj": {"expected": 360, "observed": 360, "missing_codes": []}}, "all_market_verified": false, "note": "官方当前上市名单核对代码覆盖，不独立证明每只行情日期/收盘时点；停牌仍应保留且不能把缺失当平盘", "szse_turnover_check": {"status": "within_tolerance", "date_basis": "官方接口请求日期；返回表无独立日期列", "tolerance": 0.005, "official_yuan": 790943332610.16, "snapshot_yuan": 789805589007.0, "relative_difference": 0.0014384641177837768}, "initial_missing_codes": ["689009"], "daily_supplement_codes": ["689009"], "archived_roster_sources": {"sh_main": "20261222T170013779621+0800/raw/official_roster_sh_main_retry1.json", "bj": "20261222T170013779621+0800/raw/official_roster_bj.json"}}

主观题材三问及新鲜度均待人工证据与评分；总分限制0–15。收益字段待验证买入与第三交易日行情后补充。

## 接口状态
- calendar: ok，行数=8797
- limit_up: ok，行数=32
- yesterday_pool: ok，行数=86
- broken: ok，行数=28
- limit_down: ok，行数=22
- official_roster_sh_star: ok，行数=618
- official_roster_sz: error，行数=None
- official_roster_sz_retry1: ok，行数=2905
- official_szse_summary: ok，行数=14
- market_quote_689009: ok，行数=1
- price_003004: ok，行数=1
- price_600719: ok，行数=1
- price_600797: ok，行数=1
- price_600868: ok，行数=1
- price_600996: ok，行数=1
- price_601360: ok，行数=1
- price_601595: ok，行数=1
- price_603039: ok，行数=1
- price_603051: ok，行数=1
- price_603069: ok，行数=1
- price_603080: ok，行数=1
- price_603108: ok，行数=1
- price_603109: ok，行数=1
- price_603119: ok，行数=1
- price_603135: ok，行数=1
- price_603163: ok，行数=1
- price_603171: ok，行数=1
- price_603221: ok，行数=1
- price_603232: ok，行数=1
- price_603293: ok，行数=1
- price_603307: ok，行数=1
- price_603316: ok，行数=1
- price_603360: empty_unverified，行数=0
- price_603668: ok，行数=1
- price_603690: ok，行数=1
- price_603712: ok，行数=1
- price_603777: ok，行数=1
- price_603895: ok，行数=1
- price_603926: ok，行数=1
- price_603955: ok，行数=1
- price_603956: ok，行数=1
- price_605118: ok，行数=1
- price_605186: ok，行数=1
- price_605188: ok，行数=1
- price_605289: ok，行数=1
- price_605398: ok，行数=1
- price_605488: ok，行数=1
- price_605577: ok，行数=1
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
