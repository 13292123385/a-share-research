# 2026-12-17 A股收盘复盘

状态：partial；抓取时间：2026-12-17T21:08:00.518438+08:00

采集范围：closing_snapshot；采集状态：partial；研究状态：limited

## 已验证数据（仅指公开接口指定日期返回值，不代表审计或可成交）
{"mainboard_limit_up_count": 43, "mainboard_height": 4.0, "first_board_candidates": 36, "all_day_one_word_excluded": 2, "one_word_unknown": 0, "broken_count": 23, "limit_down_count": 8, "indices": [{"name": "上证指数", "symbol": "sh000001", "date": "2026-12-17T00:00:00.000", "open": 3627.66, "close": 3616.04, "high": 3633.41, "low": 3612.02, "amount": 390367016.0}, {"name": "深证成指", "symbol": "sz399001", "date": "2026-12-17T00:00:00.000", "open": 10853.66, "close": 10813.23, "high": 10930.45, "low": 10800.97, "amount": 483184339.0}, {"name": "创业板指", "symbol": "sz399006", "date": "2026-12-17T00:00:00.000", "open": 2375.04, "close": 2366.47, "high": 2401.39, "low": 2361.05, "amount": 138957204.0}, {"name": "中证2000", "symbol": "csi932000", "date": "2026-12-17T00:00:00.000", "close": 2613.16, "source": "中证指数官网", "index_code": "932000"}]}

## 估算值
{"market": {"up": 2726, "down": 2614, "flat": 243, "turnover_yuan": 1360375138759.0, "records": 5583, "unknown_direction": 0, "unknown_amount": 0, "source": "新浪", "scope": "沪深北候选范围（以官方名单核验结果为准）", "note": "收盘后实时快照汇总；分页完整性和行情日期未获独立验证，可能含停牌平盘"}}

## 一进二
{"status": "observation_only", "denominator": 22, "promoted_count": 3, "broken_count": 4, "observation_rate": 0.13636363636363635, "verified_tradable_rate": null}

观察样本仅排除已知一字板，T字/短暂开板不保证成交。实际可交易晋级率与真实策略收益均缺失。

## 缺失数据
- 行情与官方名单代码覆盖不一致或无法核验，详见market_reconciliation

## 候选股价格覆盖
{"historical_available": 0, "historical_fetched": 0, "reused": 0, "missing_codes": [], "budget_seconds": 420, "note": "首板优先；历史价格为不复权日线，不能证明实际成交；实时快照仍为未独立核验估算"}

## 前两交易日首板后续跟踪
{"rows": 55, "prices_available": 55, "missing_archive_dates": [], "missing_price_codes": [], "budget_seconds": 300, "note": "按交易日追踪首板后第1/2个交易日，不推断成交或策略收益"}

## 市场交叉核验
{"trade_date": "2026-12-17", "status": "differences_found", "expected_count": 5582, "observed_count": 5583, "missing_codes": ["920113"], "unexpected_codes": ["002717", "688496"], "duplicate_codes": [], "unavailable_rosters": [], "exchanges": {"sh_main": {"expected": 1700, "observed": 1700, "missing_codes": []}, "sh_star": {"expected": 618, "observed": 618, "missing_codes": []}, "sz": {"expected": 2905, "observed": 2905, "missing_codes": []}, "bj": {"expected": 359, "observed": 358, "missing_codes": ["920113"]}}, "all_market_verified": false, "note": "官方当前上市名单核对代码覆盖，不独立证明每只行情日期/收盘时点；停牌仍应保留且不能把缺失当平盘", "szse_turnover_check": {"status": "within_tolerance", "date_basis": "官方接口请求日期；返回表无独立日期列", "tolerance": 0.005, "official_yuan": 727934136942.93, "snapshot_yuan": 727114673284.0, "relative_difference": 0.0011257387411057762}, "initial_missing_codes": ["301661", "689009", "920113"], "daily_supplement_codes": ["301661", "689009"], "archived_roster_sources": {}}

主观题材三问及新鲜度均待人工证据与评分；总分限制0–15。收益字段待验证买入与第三交易日行情后补充。

## 接口状态
- calendar: ok，行数=8797
- limit_up: ok，行数=48
- yesterday_pool: ok，行数=32
- broken: ok，行数=27
- limit_down: ok，行数=8
- spot: error，行数=None
- spot_fallback: ok，行数=5581
- official_roster_sh_main: ok，行数=1700
- official_roster_sh_star: ok，行数=618
- official_roster_sz: error，行数=None
- official_roster_sz_retry1: ok，行数=2905
- official_roster_bj: ok，行数=359
- official_szse_summary: ok，行数=14
- market_quote_301661: ok，行数=1
- market_quote_689009: ok，行数=1
- price_000068: ok，行数=1
- price_000546: ok，行数=1
- price_000559: ok，行数=1
- price_000586: ok，行数=1
- price_000593: ok，行数=1
- price_000676: ok，行数=1
- price_000818: ok，行数=1
- price_000890: ok，行数=1
- price_002009: ok，行数=1
- price_002031: ok，行数=1
- price_002045: ok，行数=1
- price_002058: ok，行数=1
- price_002077: ok，行数=1
- price_002133: ok，行数=1
- price_002212: ok，行数=1
- price_002467: ok，行数=1
- price_002472: ok，行数=1
- price_002480: ok，行数=1
- price_002576: ok，行数=1
- price_002641: ok，行数=1
- price_002674: ok，行数=1
- price_002692: ok，行数=1
- price_002979: ok，行数=1
- price_003021: ok，行数=1
- price_600103: ok，行数=1
- price_600171: ok，行数=1
- price_600375: ok，行数=1
- price_600403: ok，行数=1
- price_600592: ok，行数=1
- price_600641: ok，行数=1
- price_600658: ok，行数=1
- price_600712: ok，行数=1
- price_600793: ok，行数=1
- price_600854: ok，行数=1
- price_600877: ok，行数=1
- price_600903: ok，行数=1
- price_601127: ok，行数=1
- price_601777: ok，行数=1
- price_601908: ok，行数=1
- price_603040: ok，行数=1
- price_603098: ok，行数=1
- price_603119: ok，行数=1
- price_603135: ok，行数=1
- price_603196: ok，行数=1
- price_603200: ok，行数=1
- price_603203: ok，行数=1
- price_603316: ok，行数=1
- price_603399: ok，行数=1
- price_603400: ok，行数=1
- price_603637: ok，行数=1
- price_603728: ok，行数=1
- price_603926: ok，行数=1
- price_603933: ok，行数=1
- price_605488: ok，行数=1
- price_605555: ok，行数=1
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
