# 2026-12-04 A股收盘复盘

状态：complete；抓取时间：2026-12-04T21:25:53.564257+08:00

采集范围：closing_snapshot；采集状态：complete；研究状态：available

## 已验证数据（仅指公开接口指定日期返回值，不代表审计或可成交）
{"mainboard_limit_up_count": 32, "mainboard_height": 3.0, "first_board_candidates": 23, "all_day_one_word_excluded": 5, "one_word_unknown": 0, "broken_count": 25, "limit_down_count": 57, "indices": [{"name": "上证指数", "symbol": "sh000001", "date": "2026-12-04T00:00:00.000", "open": 3685.62, "close": 3618.69, "high": 3685.62, "low": 3607.62, "amount": 538890760.0}, {"name": "深证成指", "symbol": "sz399001", "date": "2026-12-04T00:00:00.000", "open": 11090.49, "close": 10701.06, "high": 11147.61, "low": 10701.06, "amount": 710847894.0}, {"name": "创业板指", "symbol": "sz399006", "date": "2026-12-04T00:00:00.000", "open": 2483.87, "close": 2354.09, "high": 2502.82, "low": 2354.09, "amount": 210440288.0}, {"name": "中证2000", "symbol": "csi932000", "date": "2026-12-04T00:00:00.000", "close": 2533.96, "source": "中证指数官网", "index_code": "932000"}]}

## 估算值
{"market": {"up": 460, "down": 5096, "flat": 26, "turnover_yuan": 2040089058593.0, "records": 5582, "unknown_direction": 0, "unknown_amount": 0, "source": "新浪", "scope": "沪深北候选范围（以官方名单核验结果为准）", "note": "收盘后实时快照汇总；分页完整性和行情日期未获独立验证，可能含停牌平盘"}}

## 一进二
{"status": "observation_only", "denominator": 55, "promoted_count": 3, "broken_count": 6, "observation_rate": 0.05454545454545454, "verified_tradable_rate": null}

观察样本仅排除已知一字板，T字/短暂开板不保证成交。实际可交易晋级率与真实策略收益均缺失。

## 缺失数据

## 候选股价格覆盖
{"historical_available": 0, "historical_fetched": 0, "reused": 0, "missing_codes": [], "budget_seconds": 420, "note": "首板优先；历史价格为不复权日线，不能证明实际成交；实时快照仍为未独立核验估算"}

## 前两交易日首板后续跟踪
{"rows": 122, "prices_available": 122, "missing_archive_dates": [], "missing_price_codes": [], "budget_seconds": 300, "note": "按交易日追踪首板后第1/2个交易日，不推断成交或策略收益"}

## 市场交叉核验
{"trade_date": "2026-12-04", "status": "code_coverage_matched", "expected_count": 5582, "observed_count": 5582, "missing_codes": [], "unexpected_codes": [], "duplicate_codes": [], "unavailable_rosters": [], "exchanges": {"sh_main": {"expected": 1700, "observed": 1700, "missing_codes": []}, "sh_star": {"expected": 619, "observed": 619, "missing_codes": []}, "sz": {"expected": 2905, "observed": 2905, "missing_codes": []}, "bj": {"expected": 358, "observed": 358, "missing_codes": []}}, "all_market_verified": false, "note": "官方当前上市名单核对代码覆盖，不独立证明每只行情日期/收盘时点；停牌仍应保留且不能把缺失当平盘", "szse_turnover_check": {"status": "within_tolerance", "date_basis": "官方接口请求日期；返回表无独立日期列", "tolerance": 0.005, "official_yuan": 1090249895129.53, "snapshot_yuan": 1089062024170.0, "relative_difference": 0.001089540081440596}, "initial_missing_codes": ["689009"], "daily_supplement_codes": ["689009"], "archived_roster_sources": {"sz": "20261204T175732235860+0800/raw/official_roster_sz_retry1.json", "bj": "20261204T175732235860+0800/raw/official_roster_bj.json"}}

主观题材三问及新鲜度均待人工证据与评分；总分限制0–15。收益字段待验证买入与第三交易日行情后补充。

## 接口状态
- calendar: ok，行数=8797
- limit_up: ok，行数=37
- yesterday_pool: ok，行数=89
- broken: ok，行数=27
- limit_down: ok，行数=57
- official_roster_sh_main: ok，行数=1700
- official_roster_sh_star: ok，行数=619
- official_szse_summary: error，行数=None
- official_szse_summary_retry: ok，行数=14
- market_quote_689009: ok，行数=1
- price_003017: ok，行数=1
- price_003029: ok，行数=1
- price_003040: ok，行数=1
- price_003042: ok，行数=1
- price_600198: ok，行数=1
- price_600212: ok，行数=1
- price_600328: ok，行数=1
- price_600378: ok，行数=1
- price_600410: ok，行数=1
- price_600470: ok，行数=1
- price_600500: ok，行数=1
- price_600510: ok，行数=1
- price_600560: ok，行数=1
- price_600579: ok，行数=1
- price_600601: ok，行数=1
- price_600605: ok，行数=1
- price_600611: ok，行数=1
- price_600722: ok，行数=1
- price_600728: ok，行数=1
- price_600810: ok，行数=1
- price_600839: ok，行数=1
- price_600892: ok，行数=1
- price_601678: ok，行数=1
- price_601869: ok，行数=1
- price_603011: ok，行数=1
- price_603029: ok，行数=1
- price_603051: ok，行数=1
- price_603080: ok，行数=1
- price_603097: ok，行数=1
- price_603109: ok，行数=1
- price_603169: ok，行数=1
- price_603206: ok，行数=1
- price_603227: ok，行数=1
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
- price_603738: ok，行数=1
- price_603823: ok，行数=1
- price_603880: ok，行数=1
- price_603881: ok，行数=1
- price_603887: ok，行数=1
- price_603958: ok，行数=1
- price_603977: ok，行数=1
- price_605128: ok，行数=1
- price_605198: ok，行数=1
- price_605289: ok，行数=1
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
