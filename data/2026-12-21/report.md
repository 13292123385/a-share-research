# 2026-12-21 A股收盘复盘

状态：partial；抓取时间：2026-12-21T17:01:42.227786+08:00

采集范围：closing_snapshot；采集状态：partial；研究状态：limited

## 已验证数据（仅指公开接口指定日期返回值，不代表审计或可成交）
{"mainboard_limit_up_count": 73, "mainboard_height": 4.0, "first_board_candidates": 64, "all_day_one_word_excluded": 3, "one_word_unknown": 0, "broken_count": 26, "limit_down_count": 9, "indices": [{"name": "上证指数", "symbol": "sh000001", "date": "2026-12-21T00:00:00.000", "open": 3613.73, "close": 3624.26, "high": 3635.61, "low": 3613.73, "amount": 414757263.0}]}

## 估算值
{"market": {"up": 4714, "down": 777, "flat": 92, "turnover_yuan": 1368462955851.0, "records": 5583, "unknown_direction": 0, "unknown_amount": 0, "source": "新浪", "scope": "沪深北候选范围（以官方名单核验结果为准）", "note": "收盘后实时快照汇总；分页完整性和行情日期未获独立验证，可能含停牌平盘"}}

## 一进二
{"status": "observation_only", "denominator": 35, "promoted_count": 2, "broken_count": 3, "observation_rate": 0.05714285714285714, "verified_tradable_rate": null}

观察样本仅排除已知一字板，T字/短暂开板不保证成交。实际可交易晋级率与真实策略收益均缺失。

## 缺失数据
- 首板后续跟踪存在历史名单或价格缺失，详见followup
- 深证成指指定日期收盘值
- 创业板指指定日期收盘值
- 中证2000指定日期收盘值

## 候选股价格覆盖
{"historical_available": 0, "historical_fetched": 0, "reused": 0, "missing_codes": [], "budget_seconds": 420, "note": "首板优先；历史价格为不复权日线，不能证明实际成交；实时快照仍为未独立核验估算"}

## 前两交易日首板后续跟踪
{"rows": 72, "prices_available": 63, "missing_archive_dates": [], "missing_price_codes": ["000572", "000881", "001382", "002005", "002235", "600719", "603307", "603758", "605188"], "budget_seconds": 300, "note": "按交易日追踪首板后第1/2个交易日，不推断成交或策略收益"}

## 市场交叉核验
{"trade_date": "2026-12-21", "status": "code_coverage_matched", "expected_count": 5583, "observed_count": 5583, "missing_codes": [], "unexpected_codes": [], "duplicate_codes": [], "unavailable_rosters": [], "exchanges": {"sh_main": {"expected": 1700, "observed": 1700, "missing_codes": []}, "sh_star": {"expected": 618, "observed": 618, "missing_codes": []}, "sz": {"expected": 2905, "observed": 2905, "missing_codes": []}, "bj": {"expected": 360, "observed": 360, "missing_codes": []}}, "all_market_verified": false, "note": "官方当前上市名单核对代码覆盖，不独立证明每只行情日期/收盘时点；停牌仍应保留且不能把缺失当平盘", "szse_turnover_check": {"status": "within_tolerance", "date_basis": "官方接口请求日期；返回表无独立日期列", "tolerance": 0.005, "official_yuan": 744320413859.3, "snapshot_yuan": 743433897194.0, "relative_difference": 0.0011910417191212874}, "initial_missing_codes": ["689009"], "daily_supplement_codes": ["689009"], "archived_roster_sources": {}}

主观题材三问及新鲜度均待人工证据与评分；总分限制0–15。收益字段待验证买入与第三交易日行情后补充。

## 接口状态
- calendar: ok，行数=8797
- limit_up: ok，行数=86
- yesterday_pool: ok，行数=50
- broken: ok，行数=31
- limit_down: ok，行数=10
- spot: error，行数=None
- spot_fallback: ok，行数=5582
- official_roster_sh_main: ok，行数=1700
- official_roster_sh_star: ok，行数=618
- official_roster_sz: error，行数=None
- official_roster_sz_retry1: ok，行数=2905
- official_roster_bj: ok，行数=360
- official_szse_summary: ok，行数=14
- market_quote_689009: ok，行数=1
- price_000566: ok，行数=1
- price_000572: empty_unverified，行数=0
- price_000573: ok，行数=1
- price_000635: ok，行数=1
- price_000678: ok，行数=1
- price_000721: ok，行数=1
- price_000796: ok，行数=1
- price_000881: empty_unverified，行数=0
- price_000888: ok，行数=1
- price_000955: ok，行数=1
- price_001208: ok，行数=1
- price_001229: ok，行数=1
- price_001317: ok，行数=1
- price_001382: empty_unverified，行数=0
- price_002005: empty_unverified，行数=0
- price_002017: ok，行数=1
- price_002031: ok，行数=1
- price_002119: ok，行数=1
- price_002163: ok，行数=1
- price_002197: ok，行数=1
- price_002235: empty_unverified，行数=0
- price_002248: ok，行数=1
- price_002255: ok，行数=1
- price_002258: ok，行数=1
- price_002268: ok，行数=1
- price_002320: ok，行数=1
- price_002368: ok，行数=1
- price_002565: ok，行数=1
- price_002583: ok，行数=1
- price_002609: ok，行数=1
- price_002617: ok，行数=1
- price_002642: ok，行数=1
- price_002660: ok，行数=1
- price_002682: ok，行数=1
- price_002693: ok，行数=1
- price_002696: ok，行数=1
- price_002724: ok，行数=1
- price_002881: ok，行数=1
- price_002888: ok，行数=1
- price_002935: ok，行数=1
- price_002968: ok，行数=1
- price_002969: ok，行数=1
- price_003030: ok，行数=1
- price_600201: ok，行数=1
- price_600381: ok，行数=1
- price_600396: ok，行数=1
- price_600444: ok，行数=1
- price_600468: ok，行数=1
- price_600654: ok，行数=1
- price_600658: ok，行数=1
- price_600719: empty_unverified，行数=0
- price_600776: ok，行数=1
- price_600785: ok，行数=1
- price_600850: ok，行数=1
- price_600868: ok，行数=1
- price_603009: ok，行数=1
- price_603051: ok，行数=1
- price_603069: ok，行数=1
- price_603109: ok，行数=1
- price_603163: ok，行数=1
- price_603169: ok，行数=1
- price_603266: ok，行数=1
- price_603307: empty_unverified，行数=0
- price_603316: ok，行数=1
- price_603335: ok，行数=1
- price_603360: ok，行数=1
- price_603400: ok，行数=1
- price_603578: ok，行数=1
- price_603668: ok，行数=1
- price_603690: ok，行数=1
- index_sh000001: error，行数=None
- index_retry_sh000001: error，行数=None
- index_fallback_sh000001: ok，行数=1
- index_sz399001: error，行数=None
- index_retry_sz399001: error，行数=None
- index_fallback_sz399001: empty_unverified，行数=0
- index_sz399006: error，行数=None
- index_retry_sz399006: error，行数=None
- index_fallback_sz399006: empty_unverified，行数=0
- index_csi932000: error，行数=None
- index_retry_csi932000: error，行数=None
- index_official_csi932000: error，行数=None
