# 2026-12-10 A股收盘复盘

状态：complete_with_limitations；抓取时间：2026-12-10T21:37:40.343101+08:00

采集范围：closing_snapshot；采集状态：complete；研究状态：limited

## 已验证数据（仅指公开接口指定日期返回值，不代表审计或可成交）
{"mainboard_limit_up_count": 55, "mainboard_height": 4.0, "first_board_candidates": 42, "all_day_one_word_excluded": 1, "one_word_unknown": 0, "broken_count": 23, "limit_down_count": 1, "indices": [{"name": "上证指数", "symbol": "sh000001", "date": "2026-12-10T00:00:00.000", "open": 3646.83, "close": 3652.71, "high": 3679.27, "low": 3628.2, "amount": 473409966.0}, {"name": "深证成指", "symbol": "sz399001", "date": "2026-12-10T00:00:00.000", "open": 10726.52, "close": 10795.1, "high": 10942.02, "low": 10688.91, "amount": 579522111.0}, {"name": "创业板指", "symbol": "sz399006", "date": "2026-12-10T00:00:00.000", "open": 2326.17, "close": 2339.31, "high": 2397.42, "low": 2314.97, "amount": 162767468.0}, {"name": "中证2000", "symbol": "csi932000", "date": "2026-12-10T00:00:00.000", "close": 2596.35, "source": "中证指数官网", "index_code": "932000"}]}

## 估算值
{"market": {"up": 4671, "down": 786, "flat": 126, "turnover_yuan": 1678654272211.0, "records": 5583, "unknown_direction": 0, "unknown_amount": 0, "source": "新浪", "scope": "沪深北候选范围（以官方名单核验结果为准）", "note": "收盘后实时快照汇总；分页完整性和行情日期未获独立验证，可能含停牌平盘"}}

## 一进二
{"status": "observation_only", "denominator": 34, "promoted_count": 7, "broken_count": 4, "observation_rate": 0.20588235294117646, "verified_tradable_rate": null}

观察样本仅排除已知一字板，T字/短暂开板不保证成交。实际可交易晋级率与真实策略收益均缺失。

## 缺失数据
- 首板后续跟踪存在历史名单或价格缺失，详见followup

## 候选股价格覆盖
{"historical_available": 0, "historical_fetched": 0, "reused": 0, "missing_codes": [], "budget_seconds": 420, "note": "首板优先；历史价格为不复权日线，不能证明实际成交；实时快照仍为未独立核验估算"}

## 前两交易日首板后续跟踪
{"rows": 119, "prices_available": 64, "missing_archive_dates": [], "missing_price_codes": ["600198", "600255", "600343", "600360", "600391", "600418", "600460", "600467", "600505", "600510", "600592", "600654", "600664", "600708", "600712", "600749", "600835", "600838", "600879", "600933", "600990", "603001", "603009", "603011", "603025", "603036", "603051", "603068", "603098", "603122", "603169", "603178", "603179", "603203", "603270", "603316", "603320", "603357", "603360", "603370", "603396", "603418", "603466", "603663", "603803", "603893", "603897", "603929", "603955", "603978", "603990", "605122", "605179", "605366", "605388"], "budget_seconds": 300, "note": "按交易日追踪首板后第1/2个交易日，不推断成交或策略收益"}

## 市场交叉核验
{"trade_date": "2026-12-10", "status": "code_coverage_matched", "expected_count": 5583, "observed_count": 5583, "missing_codes": [], "unexpected_codes": [], "duplicate_codes": [], "unavailable_rosters": [], "exchanges": {"sh_main": {"expected": 1700, "observed": 1700, "missing_codes": []}, "sh_star": {"expected": 619, "observed": 619, "missing_codes": []}, "sz": {"expected": 2906, "observed": 2906, "missing_codes": []}, "bj": {"expected": 358, "observed": 358, "missing_codes": []}}, "all_market_verified": false, "note": "官方当前上市名单核对代码覆盖，不独立证明每只行情日期/收盘时点；停牌仍应保留且不能把缺失当平盘", "szse_turnover_check": {"status": "within_tolerance", "date_basis": "官方接口请求日期；返回表无独立日期列", "tolerance": 0.005, "official_yuan": 864298509359.59, "snapshot_yuan": 863444984413.0, "relative_difference": 0.000987534905298394}, "initial_missing_codes": ["689009"], "daily_supplement_codes": ["689009"], "archived_roster_sources": {}}

主观题材三问及新鲜度均待人工证据与评分；总分限制0–15。收益字段待验证买入与第三交易日行情后补充。

## 接口状态
- calendar: ok，行数=8797
- limit_up: ok，行数=59
- yesterday_pool: ok，行数=53
- broken: ok，行数=30
- limit_down: ok，行数=1
- spot: error，行数=None
- spot_fallback: ok，行数=5582
- official_roster_sh_main: ok，行数=1700
- official_roster_sh_star: ok，行数=619
- official_roster_sz: error，行数=None
- official_roster_sz_retry1: ok，行数=2906
- official_roster_bj: ok，行数=358
- official_szse_summary: ok，行数=14
- market_quote_689009: ok，行数=1
- price_000017: ok，行数=1
- price_000066: ok，行数=1
- price_000428: ok，行数=1
- price_000506: ok，行数=1
- price_000525: ok，行数=1
- price_000526: ok，行数=1
- price_000547: ok，行数=1
- price_000555: ok，行数=1
- price_000573: ok，行数=1
- price_000592: ok，行数=1
- price_000668: ok，行数=1
- price_000678: ok，行数=1
- price_000716: ok，行数=1
- price_000788: ok，行数=1
- price_000888: ok，行数=1
- price_000889: ok，行数=1
- price_000905: ok，行数=1
- price_001212: ok，行数=1
- price_001223: ok，行数=1
- price_001255: ok，行数=1
- price_001280: ok，行数=1
- price_001282: ok，行数=1
- price_001337: ok，行数=1
- price_002017: ok，行数=1
- price_002045: ok，行数=1
- price_002069: ok，行数=1
- price_002076: ok，行数=1
- price_002086: ok，行数=1
- price_002123: ok，行数=1
- price_002131: ok，行数=1
- price_002149: ok，行数=1
- price_002164: ok，行数=1
- price_002208: ok，行数=1
- price_002272: ok，行数=1
- price_002297: ok，行数=1
- price_002331: ok，行数=1
- price_002338: ok，行数=1
- price_002339: ok，行数=1
- price_002456: ok，行数=1
- price_002467: ok，行数=1
- price_002531: ok，行数=1
- price_002657: ok，行数=1
- price_002692: ok，行数=1
- price_002696: ok，行数=1
- price_002708: ok，行数=1
- price_002724: ok，行数=1
- price_002735: ok，行数=1
- price_002786: ok，行数=1
- price_002811: ok，行数=1
- price_002819: ok，行数=1
- price_002843: ok，行数=1
- price_002849: ok，行数=1
- price_002889: ok，行数=1
- price_002897: ok，行数=1
- price_002899: ok，行数=1
- price_002955: ok，行数=1
- price_002997: ok，行数=1
- price_003005: ok，行数=1
- price_003029: ok，行数=1
- price_003033: ok，行数=1
- price_600114: ok，行数=1
- price_600120: ok，行数=1
- price_600162: ok，行数=1
- price_600173: ok，行数=1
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
