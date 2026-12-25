# 2026-12-25 A股收盘复盘

状态：complete_with_limitations；抓取时间：2026-12-25T21:44:01.735441+08:00

采集范围：closing_snapshot；采集状态：complete；研究状态：limited

## 已验证数据（仅指公开接口指定日期返回值，不代表审计或可成交）
{"mainboard_limit_up_count": 23, "mainboard_height": 4.0, "first_board_candidates": 16, "all_day_one_word_excluded": 1, "one_word_unknown": 0, "broken_count": 13, "limit_down_count": 66, "indices": [{"name": "上证指数", "symbol": "sh000001", "date": "2026-12-25T00:00:00.000", "open": 3577.83, "close": 3557.74, "high": 3600.39, "low": 3555.59, "amount": 386261986.0}, {"name": "深证成指", "symbol": "sz399001", "date": "2026-12-25T00:00:00.000", "open": 10447.41, "close": 10310.05, "high": 10519.89, "low": 10310.05, "amount": 516677661.0}, {"name": "创业板指", "symbol": "sz399006", "date": "2026-12-25T00:00:00.000", "open": 2226.02, "close": 2189.33, "high": 2250.14, "low": 2189.33, "amount": 145965306.0}, {"name": "中证2000", "symbol": "csi932000", "date": "2026-12-25T00:00:00.000", "close": 2479.69, "source": "中证指数官网", "index_code": "932000"}]}

## 估算值
{"market": {"up": 735, "down": 4788, "flat": 62, "turnover_yuan": 1234995392452.0, "records": 5585, "unknown_direction": 0, "unknown_amount": 0, "source": "新浪", "scope": "沪深北候选范围（以官方名单核验结果为准）", "note": "收盘后实时快照汇总；分页完整性和行情日期未获独立验证，可能含停牌平盘"}}

## 一进二
{"status": "observation_only", "denominator": 48, "promoted_count": 3, "broken_count": 3, "observation_rate": 0.0625, "verified_tradable_rate": null}

观察样本仅排除已知一字板，T字/短暂开板不保证成交。实际可交易晋级率与真实策略收益均缺失。

## 缺失数据
- 首板后续跟踪存在历史名单或价格缺失，详见followup

## 候选股价格覆盖
{"historical_available": 0, "historical_fetched": 0, "reused": 0, "missing_codes": [], "budget_seconds": 420, "note": "首板优先；历史价格为不复权日线，不能证明实际成交；实时快照仍为未独立核验估算"}

## 前两交易日首板后续跟踪
{"rows": 74, "prices_available": 70, "missing_archive_dates": [], "missing_price_codes": ["603926", "603976", "605108", "605288"], "budget_seconds": 300, "note": "按交易日追踪首板后第1/2个交易日，不推断成交或策略收益"}

## 市场交叉核验
{"trade_date": "2026-12-25", "status": "code_coverage_matched", "expected_count": 5585, "observed_count": 5585, "missing_codes": [], "unexpected_codes": [], "duplicate_codes": [], "unavailable_rosters": [], "exchanges": {"sh_main": {"expected": 1700, "observed": 1700, "missing_codes": []}, "sh_star": {"expected": 619, "observed": 619, "missing_codes": []}, "sz": {"expected": 2906, "observed": 2906, "missing_codes": []}, "bj": {"expected": 360, "observed": 360, "missing_codes": []}}, "all_market_verified": false, "note": "官方当前上市名单核对代码覆盖，不独立证明每只行情日期/收盘时点；停牌仍应保留且不能把缺失当平盘", "szse_turnover_check": {"status": "within_tolerance", "date_basis": "官方接口请求日期；返回表无独立日期列", "tolerance": 0.005, "official_yuan": 671327607601.74, "snapshot_yuan": 670068381486.0, "relative_difference": 0.001875725207009536}, "initial_missing_codes": ["689009"], "daily_supplement_codes": ["689009"], "archived_roster_sources": {}}

主观题材三问及新鲜度均待人工证据与评分；总分限制0–15。收益字段待验证买入与第三交易日行情后补充。

## 接口状态
- calendar: ok，行数=8797
- limit_up: ok，行数=24
- yesterday_pool: ok，行数=62
- broken: ok，行数=15
- limit_down: ok，行数=66
- spot: error，行数=None
- spot_fallback: ok，行数=5584
- official_roster_sh_main: ok，行数=1700
- official_roster_sh_star: ok，行数=619
- official_roster_sz: error，行数=None
- official_roster_sz_retry1: ok，行数=2906
- official_roster_bj: ok，行数=360
- official_szse_summary: ok，行数=14
- market_quote_689009: ok，行数=1
- price_000026: ok，行数=1
- price_000628: ok，行数=1
- price_000700: ok，行数=1
- price_000837: ok，行数=1
- price_000985: ok，行数=1
- price_001278: ok，行数=1
- price_001296: ok，行数=1
- price_001326: ok，行数=1
- price_001339: ok，行数=1
- price_002005: ok，行数=1
- price_002017: ok，行数=1
- price_002086: ok，行数=1
- price_002104: ok，行数=1
- price_002126: ok，行数=1
- price_002164: ok，行数=1
- price_002172: ok，行数=1
- price_002191: ok，行数=1
- price_002197: ok，行数=1
- price_002212: ok，行数=1
- price_002232: ok，行数=1
- price_002242: ok，行数=1
- price_002292: ok，行数=1
- price_002347: ok，行数=1
- price_002472: ok，行数=1
- price_002519: ok，行数=1
- price_002584: ok，行数=1
- price_002681: ok，行数=1
- price_002696: ok，行数=1
- price_002708: ok，行数=1
- price_002724: ok，行数=1
- price_002870: ok，行数=1
- price_002872: ok，行数=1
- price_002889: ok，行数=1
- price_002903: ok，行数=1
- price_002969: ok，行数=1
- price_002979: ok，行数=1
- price_003012: ok，行数=1
- price_003033: ok，行数=1
- price_003039: ok，行数=1
- price_003040: ok，行数=1
- price_003043: ok，行数=1
- price_600114: ok，行数=1
- price_600293: ok，行数=1
- price_600376: ok，行数=1
- price_600467: ok，行数=1
- price_600571: ok，行数=1
- price_600579: ok，行数=1
- price_600721: ok，行数=1
- price_601777: ok，行数=1
- price_603009: ok，行数=1
- price_603028: ok，行数=1
- price_603106: ok，行数=1
- price_603112: ok，行数=1
- price_603113: ok，行数=1
- price_603122: ok，行数=1
- price_603135: ok，行数=1
- price_603221: ok，行数=1
- price_603270: ok，行数=1
- price_603284: ok，行数=1
- price_603307: ok，行数=1
- price_603335: ok，行数=1
- price_603337: ok，行数=1
- price_603348: ok，行数=1
- price_603578: ok，行数=1
- price_603580: ok，行数=1
- price_603626: ok，行数=1
- price_603662: ok，行数=1
- price_603755: ok，行数=1
- price_603880: ok，行数=1
- price_603915: ok，行数=1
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
