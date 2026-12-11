# 2026-12-11 A股收盘复盘

状态：partial；抓取时间：2026-12-11T18:19:57.864511+08:00

采集范围：closing_snapshot；采集状态：partial；研究状态：limited

## 已验证数据（仅指公开接口指定日期返回值，不代表审计或可成交）
{"mainboard_limit_up_count": 53, "mainboard_height": 5.0, "first_board_candidates": 38, "all_day_one_word_excluded": 3, "one_word_unknown": 0, "broken_count": 15, "limit_down_count": 6, "indices": [{"name": "上证指数", "symbol": "sh000001", "date": "2026-12-11T00:00:00.000", "open": 3616.7, "close": 3629.1, "high": 3634.02, "low": 3604.43, "amount": 558403534.0}, {"name": "深证成指", "symbol": "sz399001", "date": "2026-12-11T00:00:00.000", "open": 10571.95, "close": 10684.36, "high": 10741.99, "low": 10530.46, "amount": 613735966.0}, {"name": "创业板指", "symbol": "sz399006", "date": "2026-12-11T00:00:00.000", "open": 2274.2, "close": 2316.96, "high": 2341.09, "low": 2262.48, "amount": 165702715.0}]}

## 估算值
{"market": {"up": 2924, "down": 2479, "flat": 180, "turnover_yuan": 1724715303495.0, "records": 5583, "unknown_direction": 0, "unknown_amount": 0, "source": "新浪", "scope": "沪深北候选范围（以官方名单核验结果为准）", "note": "收盘后实时快照汇总；分页完整性和行情日期未获独立验证，可能含停牌平盘"}}

## 一进二
{"status": "observation_only", "denominator": 42, "promoted_count": 11, "broken_count": 1, "observation_rate": 0.2619047619047619, "verified_tradable_rate": null}

观察样本仅排除已知一字板，T字/短暂开板不保证成交。实际可交易晋级率与真实策略收益均缺失。

## 缺失数据
- 首板后续跟踪存在历史名单或价格缺失，详见followup
- 中证2000指定日期收盘值

## 候选股价格覆盖
{"historical_available": 0, "historical_fetched": 0, "reused": 0, "missing_codes": [], "budget_seconds": 420, "note": "首板优先；历史价格为不复权日线，不能证明实际成交；实时快照仍为未独立核验估算"}

## 前两交易日首板后续跟踪
{"rows": 76, "prices_available": 64, "missing_archive_dates": [], "missing_price_codes": ["603203", "603320", "603324", "603357", "603370", "603418", "603890", "603929", "603955", "605179", "605366", "605577"], "budget_seconds": 300, "note": "按交易日追踪首板后第1/2个交易日，不推断成交或策略收益"}

## 市场交叉核验
{"trade_date": "2026-12-11", "status": "code_coverage_matched", "expected_count": 5583, "observed_count": 5583, "missing_codes": [], "unexpected_codes": [], "duplicate_codes": [], "unavailable_rosters": [], "exchanges": {"sh_main": {"expected": 1700, "observed": 1700, "missing_codes": []}, "sh_star": {"expected": 618, "observed": 618, "missing_codes": []}, "sz": {"expected": 2906, "observed": 2906, "missing_codes": []}, "bj": {"expected": 359, "observed": 359, "missing_codes": []}}, "all_market_verified": false, "note": "官方当前上市名单核对代码覆盖，不独立证明每只行情日期/收盘时点；停牌仍应保留且不能把缺失当平盘", "szse_turnover_check": {"status": "within_tolerance", "date_basis": "官方接口请求日期；返回表无独立日期列", "tolerance": 0.005, "official_yuan": 865415215207.49, "snapshot_yuan": 862287542101.0, "relative_difference": 0.00361407224131148}, "initial_missing_codes": ["689009"], "daily_supplement_codes": ["689009"], "archived_roster_sources": {}}

主观题材三问及新鲜度均待人工证据与评分；总分限制0–15。收益字段待验证买入与第三交易日行情后补充。

## 接口状态
- calendar: ok，行数=8797
- limit_up: ok，行数=57
- yesterday_pool: ok，行数=59
- broken: ok，行数=15
- limit_down: ok，行数=6
- spot: error，行数=None
- spot_fallback: ok，行数=5582
- official_roster_sh_main: ok，行数=1700
- official_roster_sh_star: ok，行数=618
- official_roster_sz: error，行数=None
- official_roster_sz_retry1: ok，行数=2906
- official_roster_bj: ok，行数=359
- official_szse_summary: ok，行数=14
- market_quote_689009: ok，行数=1
- price_000030: ok，行数=1
- price_000066: ok，行数=1
- price_000428: ok，行数=1
- price_000430: ok，行数=1
- price_000530: ok，行数=1
- price_000555: ok，行数=1
- price_000592: ok，行数=1
- price_000668: ok，行数=1
- price_000799: ok，行数=1
- price_000812: ok，行数=1
- price_000888: ok，行数=1
- price_000905: ok，行数=1
- price_000910: ok，行数=1
- price_000978: ok，行数=1
- price_001212: ok，行数=1
- price_001255: ok，行数=1
- price_002017: ok，行数=1
- price_002059: ok，行数=1
- price_002066: ok，行数=1
- price_002076: ok，行数=1
- price_002104: ok，行数=1
- price_002123: ok，行数=1
- price_002148: ok，行数=1
- price_002248: ok，行数=1
- price_002339: ok，行数=1
- price_002354: ok，行数=1
- price_002406: ok，行数=1
- price_002570: ok，行数=1
- price_002579: ok，行数=1
- price_002612: ok，行数=1
- price_002631: ok，行数=1
- price_002642: ok，行数=1
- price_002657: ok，行数=1
- price_002685: ok，行数=1
- price_002696: ok，行数=1
- price_002724: ok，行数=1
- price_002811: ok，行数=1
- price_002868: ok，行数=1
- price_002889: ok，行数=1
- price_003004: ok，行数=1
- price_003005: ok，行数=1
- price_003029: ok，行数=1
- price_003033: ok，行数=1
- price_600114: ok，行数=1
- price_600120: ok，行数=1
- price_600185: ok，行数=1
- price_600198: ok，行数=1
- price_600381: ok，行数=1
- price_600622: ok，行数=1
- price_600654: ok，行数=1
- price_600658: ok，行数=1
- price_600702: ok，行数=1
- price_600712: ok，行数=1
- price_600749: ok，行数=1
- price_600797: ok，行数=1
- price_600933: ok，行数=1
- price_600983: ok，行数=1
- price_603025: ok，行数=1
- price_603027: ok，行数=1
- price_603122: ok，行数=1
- price_603166: ok，行数=1
- price_603179: ok，行数=1
- price_603185: ok，行数=1
- price_603191: ok，行数=1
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
