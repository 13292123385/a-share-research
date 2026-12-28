# 2026-12-28 A股收盘复盘

状态：complete；抓取时间：2026-12-28T22:23:10.384601+08:00

采集范围：closing_snapshot；采集状态：complete；研究状态：available

## 已验证数据（仅指公开接口指定日期返回值，不代表审计或可成交）
{"mainboard_limit_up_count": 41, "mainboard_height": 3.0, "first_board_candidates": 35, "all_day_one_word_excluded": 1, "one_word_unknown": 0, "broken_count": 13, "limit_down_count": 45, "indices": [{"name": "上证指数", "symbol": "sh000001", "date": "2026-12-28T00:00:00.000", "open": 3548.47, "close": 3553.67, "high": 3562.59, "low": 3545.27, "amount": 380010475.0}, {"name": "深证成指", "symbol": "sz399001", "date": "2026-12-28T00:00:00.000", "open": 10262.56, "close": 10274.88, "high": 10343.61, "low": 10225.6, "amount": 456099394.0}, {"name": "创业板指", "symbol": "sz399006", "date": "2026-12-28T00:00:00.000", "open": 2177.17, "close": 2194.4, "high": 2212.06, "low": 2169.23, "amount": 126144249.0}, {"name": "中证2000", "symbol": "csi932000", "date": "2026-12-28T00:00:00.000", "close": 2467.33, "source": "中证指数官网", "index_code": "932000"}]}

## 估算值
{"market": {"up": 2030, "down": 3355, "flat": 200, "turnover_yuan": 1141081989977.0, "records": 5585, "unknown_direction": 0, "unknown_amount": 0, "source": "新浪", "scope": "沪深北候选范围（以官方名单核验结果为准）", "note": "收盘后实时快照汇总；分页完整性和行情日期未获独立验证，可能含停牌平盘"}}

## 一进二
{"status": "observation_only", "denominator": 16, "promoted_count": 5, "broken_count": 1, "observation_rate": 0.3125, "verified_tradable_rate": null}

观察样本仅排除已知一字板，T字/短暂开板不保证成交。实际可交易晋级率与真实策略收益均缺失。

## 缺失数据

## 候选股价格覆盖
{"historical_available": 0, "historical_fetched": 0, "reused": 0, "missing_codes": [], "budget_seconds": 420, "note": "首板优先；历史价格为不复权日线，不能证明实际成交；实时快照仍为未独立核验估算"}

## 前两交易日首板后续跟踪
{"rows": 65, "prices_available": 65, "missing_archive_dates": [], "missing_price_codes": [], "budget_seconds": 300, "note": "按交易日追踪首板后第1/2个交易日，不推断成交或策略收益"}

## 市场交叉核验
{"trade_date": "2026-12-28", "status": "code_coverage_matched", "expected_count": 5585, "observed_count": 5585, "missing_codes": [], "unexpected_codes": [], "duplicate_codes": [], "unavailable_rosters": [], "exchanges": {"sh_main": {"expected": 1700, "observed": 1700, "missing_codes": []}, "sh_star": {"expected": 619, "observed": 619, "missing_codes": []}, "sz": {"expected": 2906, "observed": 2906, "missing_codes": []}, "bj": {"expected": 360, "observed": 360, "missing_codes": []}}, "all_market_verified": false, "note": "官方当前上市名单核对代码覆盖，不独立证明每只行情日期/收盘时点；停牌仍应保留且不能把缺失当平盘", "szse_turnover_check": {"status": "within_tolerance", "date_basis": "官方接口请求日期；返回表无独立日期列", "tolerance": 0.005, "official_yuan": 614880934415.76, "snapshot_yuan": 614045430015.0, "relative_difference": 0.001358806809571806}, "initial_missing_codes": [], "daily_supplement_codes": [], "archived_roster_sources": {"sh_main": "20261228T161903478966+0800/raw/official_roster_sh_main.json", "sh_star": "20261228T161903478966+0800/raw/official_roster_sh_star.json", "sz": "20261228T161903478966+0800/raw/official_roster_sz_retry1.json", "bj": "20261228T161903478966+0800/raw/official_roster_bj.json"}}

主观题材三问及新鲜度均待人工证据与评分；总分限制0–15。收益字段待验证买入与第三交易日行情后补充。

## 接口状态
- calendar: ok，行数=9040
- limit_up: ok，行数=44
- yesterday_pool: ok，行数=24
- broken: ok，行数=16
- limit_down: ok，行数=46
- official_szse_summary: error，行数=None
- official_szse_summary_retry: ok，行数=14
- price_000026: ok，行数=1
- price_000700: ok，行数=1
- price_000985: ok，行数=1
- price_001326: ok，行数=1
- price_001339: ok，行数=1
- price_002012: ok，行数=1
- price_002126: ok，行数=1
- price_002164: ok，行数=1
- price_002212: ok，行数=1
- price_002232: ok，行数=1
- price_002235: ok，行数=1
- price_002292: ok，行数=1
- price_002347: ok，行数=1
- price_002439: ok，行数=1
- price_002472: ok，行数=1
- price_002474: ok，行数=1
- price_002645: ok，行数=1
- price_002681: ok，行数=1
- price_002702: ok，行数=1
- price_002708: ok，行数=1
- price_002724: ok，行数=1
- price_002870: ok，行数=1
- price_002872: ok，行数=1
- price_002889: ok，行数=1
- price_002903: ok，行数=1
- price_002979: ok，行数=1
- price_003033: ok，行数=1
- price_600058: ok，行数=1
- price_600152: ok，行数=1
- price_600293: ok，行数=1
- price_600376: ok，行数=1
- price_600868: ok，行数=1
- price_601777: ok，行数=1
- price_603009: ok，行数=1
- price_603028: ok，行数=1
- price_603106: ok，行数=1
- price_603232: ok，行数=1
- price_603270: ok，行数=1
- price_603284: ok，行数=1
- price_603337: ok，行数=1
- price_603348: ok，行数=1
- price_603580: ok，行数=1
- price_603626: ok，行数=1
- price_603662: ok，行数=1
- price_603906: ok，行数=1
- price_603915: ok，行数=1
- price_603926: ok，行数=1
- price_603976: ok，行数=1
- price_605288: ok，行数=1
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
