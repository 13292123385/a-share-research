# 2026-12-22 A股收盘复盘

状态：partial；抓取时间：2026-12-22T17:00:13.779621+08:00

采集范围：closing_snapshot；采集状态：partial；研究状态：limited

## 已验证数据（仅指公开接口指定日期返回值，不代表审计或可成交）
{"mainboard_limit_up_count": 31, "mainboard_height": 4.0, "first_board_candidates": 19, "all_day_one_word_excluded": 2, "one_word_unknown": 1, "broken_count": 24, "limit_down_count": 22, "indices": [{"name": "上证指数", "symbol": "sh000001", "date": "2026-12-22T00:00:00.000", "open": 3620.39, "close": 3603.06, "high": 3627.82, "low": 3595.26, "amount": 409394689.0}, {"name": "深证成指", "symbol": "sz399001", "date": "2026-12-22T00:00:00.000", "open": 10810.58, "close": 10621.37, "high": 10871.72, "low": 10620.22, "amount": 539738464.0}]}

## 估算值
{"market": {"up": 1080, "down": 4404, "flat": 98, "turnover_yuan": 1442786458035.0, "records": 5582, "unknown_direction": 0, "unknown_amount": 0, "source": "新浪", "scope": "沪深北候选范围（以官方名单核验结果为准）", "note": "收盘后实时快照汇总；分页完整性和行情日期未获独立验证，可能含停牌平盘"}}

## 一进二
{"status": "observation_only", "denominator": 63, "promoted_count": 8, "broken_count": 6, "observation_rate": 0.12698412698412698, "verified_tradable_rate": null}

观察样本仅排除已知一字板，T字/短暂开板不保证成交。实际可交易晋级率与真实策略收益均缺失。

## 缺失数据
- 行情与官方名单代码覆盖不一致或无法核验，详见market_reconciliation
- 深圳A股成交额交叉核验未通过或不可比较
- 首板后续跟踪存在历史名单或价格缺失，详见followup
- 创业板指指定日期收盘值
- 中证2000指定日期收盘值

## 候选股价格覆盖
{"historical_available": 0, "historical_fetched": 0, "reused": 0, "missing_codes": [], "budget_seconds": 420, "note": "首板优先；历史价格为不复权日线，不能证明实际成交；实时快照仍为未独立核验估算"}

## 前两交易日首板后续跟踪
{"rows": 100, "prices_available": 62, "missing_archive_dates": [], "missing_price_codes": ["003004", "600719", "600797", "600868", "600996", "601360", "601595", "603039", "603051", "603069", "603080", "603108", "603109", "603119", "603135", "603163", "603171", "603221", "603232", "603293", "603307", "603316", "603360", "603668", "603690", "603712", "603777", "603895", "603926", "603955", "603956", "605118", "605186", "605188", "605289", "605398", "605488", "605577"], "budget_seconds": 300, "note": "按交易日追踪首板后第1/2个交易日，不推断成交或策略收益"}

## 市场交叉核验
{"trade_date": "2026-12-22", "status": "unavailable", "expected_count": null, "observed_count": 5582, "missing_codes": [], "unexpected_codes": null, "duplicate_codes": [], "unavailable_rosters": ["sh_star", "sz"], "exchanges": {"sh_main": {"expected": 1700, "observed": 1700, "missing_codes": []}, "bj": {"expected": 360, "observed": 360, "missing_codes": []}}, "all_market_verified": false, "note": "官方当前上市名单核对代码覆盖，不独立证明每只行情日期/收盘时点；停牌仍应保留且不能把缺失当平盘", "szse_turnover_check": {"status": "not_comparable", "date_basis": "官方接口请求日期；返回表无独立日期列", "tolerance": 0.005}, "initial_missing_codes": [], "daily_supplement_codes": [], "archived_roster_sources": {}}

主观题材三问及新鲜度均待人工证据与评分；总分限制0–15。收益字段待验证买入与第三交易日行情后补充。

## 接口状态
- calendar: ok，行数=8797
- limit_up: ok，行数=32
- yesterday_pool: ok，行数=86
- broken: ok，行数=28
- limit_down: ok，行数=22
- spot: error，行数=None
- spot_fallback: ok，行数=5582
- official_roster_sh_main: error，行数=None
- official_roster_sh_main_retry1: ok，行数=1700
- official_roster_sh_star: error，行数=None
- official_roster_sh_star_retry1: error，行数=None
- official_roster_sh_star_retry2: error，行数=None
- official_roster_sz: error，行数=None
- official_roster_sz_retry1: error，行数=None
- official_roster_sz_retry2: error，行数=None
- official_roster_bj: ok，行数=360
- official_szse_summary: error，行数=None
- official_szse_summary_retry: error，行数=None
- price_000058: ok，行数=1
- price_000066: ok，行数=1
- price_000525: ok，行数=1
- price_000555: ok，行数=1
- price_000566: ok，行数=1
- price_000572: ok，行数=1
- price_000635: ok，行数=1
- price_000721: ok，行数=1
- price_000736: ok，行数=1
- price_000796: ok，行数=1
- price_000888: ok，行数=1
- price_000955: ok，行数=1
- price_001220: ok，行数=1
- price_001311: ok，行数=1
- price_001325: ok，行数=1
- price_001326: ok，行数=1
- price_002005: ok，行数=1
- price_002017: ok，行数=1
- price_002021: ok，行数=1
- price_002031: ok，行数=1
- price_002076: ok，行数=1
- price_002099: ok，行数=1
- price_002104: ok，行数=1
- price_002119: ok，行数=1
- price_002131: ok，行数=1
- price_002139: ok，行数=1
- price_002163: ok，行数=1
- price_002212: ok，行数=1
- price_002238: ok，行数=1
- price_002248: ok，行数=1
- price_002255: ok，行数=1
- price_002258: ok，行数=1
- price_002317: ok，行数=1
- price_002320: ok，行数=1
- price_002432: ok，行数=1
- price_002439: ok，行数=1
- price_002482: ok，行数=1
- price_002491: ok，行数=1
- price_002506: ok，行数=1
- price_002530: ok，行数=1
- price_002565: ok，行数=1
- price_002609: ok，行数=1
- price_002617: ok，行数=1
- price_002642: ok，行数=1
- price_002682: ok，行数=1
- price_002693: ok，行数=1
- price_002696: ok，行数=1
- price_002878: ok，行数=1
- price_002903: ok，行数=1
- price_002912: ok，行数=1
- price_002987: ok，行数=1
- price_003004: empty_unverified，行数=0
- price_003029: ok，行数=1
- price_600165: ok，行数=1
- price_600234: ok，行数=1
- price_600391: ok，行数=1
- price_600396: ok，行数=1
- price_600446: ok，行数=1
- price_600536: ok，行数=1
- price_600571: ok，行数=1
- price_600611: ok，行数=1
- price_600650: ok，行数=1
- price_600658: ok，行数=1
- index_sh000001: error，行数=None
- index_retry_sh000001: error，行数=None
- index_fallback_sh000001: ok，行数=1
- index_sz399001: error，行数=None
- index_retry_sz399001: error，行数=None
- index_fallback_sz399001: ok，行数=1
- index_sz399006: error，行数=None
- index_retry_sz399006: error，行数=None
- index_fallback_sz399006: empty_unverified，行数=0
- index_csi932000: error，行数=None
- index_retry_csi932000: error，行数=None
- index_official_csi932000: error，行数=None
