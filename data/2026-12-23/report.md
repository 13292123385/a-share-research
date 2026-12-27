# 2026-12-23 A股收盘复盘

状态：complete；抓取时间：2026-12-27T16:55:08.705735+08:00

采集范围：closing_snapshot；采集状态：complete；研究状态：available

## 已验证数据（仅指公开接口指定日期返回值，不代表审计或可成交）
{"mainboard_limit_up_count": 30, "mainboard_height": 5.0, "first_board_candidates": 25, "all_day_one_word_excluded": 2, "one_word_unknown": 0, "broken_count": 17, "limit_down_count": 24, "indices": [{"name": "上证指数", "symbol": "sh000001", "date": "2026-12-23", "open": 3592.74, "close": 3578.63, "high": 3606.91, "low": 3568.37, "volume": 395535632, "amount": 591529821012.2}, {"name": "深证成指", "symbol": "sz399001", "date": "2026-12-23T00:00:00.000", "open": 10608.56, "close": 10437.29, "high": 10637.39, "low": 10415.49, "amount": 522800972.0}, {"name": "创业板指", "symbol": "sz399006", "date": "2026-12-23T00:00:00.000", "open": 2286.33, "close": 2227.33, "high": 2290.3, "low": 2222.1, "amount": 142916358.0}, {"name": "中证2000", "symbol": "csi932000", "date": "2026-12-23T00:00:00.000", "close": 2544.26, "source": "中证指数官网", "index_code": "932000"}]}

## 估算值
{"market": {"up": 717, "down": 4815, "flat": 52, "turnover_yuan": 1319017929456.0, "records": 5584, "unknown_direction": 0, "unknown_amount": 0, "source": "新浪", "scope": "沪深北候选范围（以官方名单核验结果为准）", "note": "收盘后实时快照汇总；分页完整性和行情日期未获独立验证，可能含停牌平盘"}}

## 一进二
{"status": "observation_only", "denominator": 19, "promoted_count": 4, "broken_count": 4, "observation_rate": 0.21052631578947367, "verified_tradable_rate": null}

观察样本仅排除已知一字板，T字/短暂开板不保证成交。实际可交易晋级率与真实策略收益均缺失。

## 缺失数据

## 候选股价格覆盖
{"historical_available": 0, "historical_fetched": 0, "reused": 0, "missing_codes": [], "budget_seconds": 420, "note": "首板优先；历史价格为不复权日线，不能证明实际成交；实时快照仍为未独立核验估算"}

## 前两交易日首板后续跟踪
{"rows": 83, "prices_available": 83, "missing_archive_dates": [], "missing_price_codes": [], "budget_seconds": 300, "note": "按交易日追踪首板后第1/2个交易日，不推断成交或策略收益"}

## 市场交叉核验
{"trade_date": "2026-12-23", "status": "code_coverage_matched", "expected_count": 5584, "observed_count": 5584, "missing_codes": [], "unexpected_codes": [], "duplicate_codes": [], "unavailable_rosters": [], "exchanges": {"sh_main": {"expected": 1700, "observed": 1700, "missing_codes": []}, "sh_star": {"expected": 618, "observed": 618, "missing_codes": []}, "sz": {"expected": 2906, "observed": 2906, "missing_codes": []}, "bj": {"expected": 360, "observed": 360, "missing_codes": []}}, "all_market_verified": false, "note": "官方当前上市名单核对代码覆盖，不独立证明每只行情日期/收盘时点；停牌仍应保留且不能把缺失当平盘", "szse_turnover_check": {"status": "within_tolerance", "date_basis": "官方接口请求日期；返回表无独立日期列", "tolerance": 0.005, "official_yuan": 720357279431.3201, "snapshot_yuan": 719462217709.0, "relative_difference": 0.0012425247136069301}, "initial_missing_codes": [], "daily_supplement_codes": [], "archived_roster_sources": {"sh_main": "20261223T181339083837+0800/raw/official_roster_sh_main.json", "sh_star": "20261223T181339083837+0800/raw/official_roster_sh_star.json", "sz": "20261223T181339083837+0800/raw/official_roster_sz_retry1.json", "bj": "20261223T181339083837+0800/raw/official_roster_bj.json"}}

主观题材三问及新鲜度均待人工证据与评分；总分限制0–15。收益字段待验证买入与第三交易日行情后补充。

## 接口状态
- calendar: ok，行数=8797
- limit_up: ok，行数=32
- yesterday_pool: ok，行数=31
- broken: ok，行数=18
- limit_down: ok，行数=24
- official_szse_summary: error，行数=None
- official_szse_summary_retry: ok，行数=14
- price_603696: ok，行数=1
- price_603712: ok，行数=1
- price_603719: ok，行数=1
- price_603755: ok，行数=1
- price_603777: ok，行数=1
- price_603895: ok，行数=1
- price_603926: ok，行数=1
- price_603955: ok，行数=1
- price_603956: ok，行数=1
- price_605118: ok，行数=1
- price_605186: ok，行数=1
- price_605289: ok，行数=1
- price_605398: ok，行数=1
- price_605488: ok，行数=1
- price_605577: ok，行数=1
- index_sh000001: ok，行数=1
- index_sz399001: error，行数=None
- index_retry_sz399001: error，行数=None
- index_fallback_sz399001: ok，行数=1
- index_sz399006: error，行数=None
- index_retry_sz399006: error，行数=None
- index_fallback_sz399006: ok，行数=1
- index_csi932000: error，行数=None
- index_retry_csi932000: error，行数=None
- index_official_csi932000: ok，行数=1
