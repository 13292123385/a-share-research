# 2026-12-10 A股收盘复盘

状态：complete；抓取时间：2026-12-18T10:24:33.188306+08:00

采集范围：closing_snapshot；采集状态：complete；研究状态：available

## 已验证数据（仅指公开接口指定日期返回值，不代表审计或可成交）
{"mainboard_limit_up_count": 55, "mainboard_height": 4.0, "first_board_candidates": 42, "all_day_one_word_excluded": 1, "one_word_unknown": 0, "broken_count": 23, "limit_down_count": 1, "indices": [{"name": "上证指数", "symbol": "sh000001", "date": "2026-12-10", "open": 3646.83, "close": 3652.71, "high": 3679.27, "low": 3628.2, "volume": 473409966, "amount": 803781366933.7}, {"name": "深证成指", "symbol": "sz399001", "date": "2026-12-10T00:00:00.000", "open": 10726.52, "close": 10795.1, "high": 10942.02, "low": 10688.91, "amount": 579522111.0}, {"name": "创业板指", "symbol": "sz399006", "date": "2026-12-10", "open": 2326.17, "close": 2339.31, "high": 2397.42, "low": 2314.97, "volume": 171584246, "amount": 401020895362.81}, {"name": "中证2000", "symbol": "csi932000", "date": "2026-12-10T00:00:00.000", "close": 2596.35, "source": "中证指数官网", "index_code": "932000"}]}

## 估算值
{"market": {"up": 4671, "down": 786, "flat": 126, "turnover_yuan": 1678654272211.0, "records": 5583, "unknown_direction": 0, "unknown_amount": 0, "source": "新浪", "scope": "沪深北候选范围（以官方名单核验结果为准）", "note": "收盘后实时快照汇总；分页完整性和行情日期未获独立验证，可能含停牌平盘"}}

## 一进二
{"status": "observation_only", "denominator": 34, "promoted_count": 7, "broken_count": 4, "observation_rate": 0.20588235294117646, "verified_tradable_rate": null}

观察样本仅排除已知一字板，T字/短暂开板不保证成交。实际可交易晋级率与真实策略收益均缺失。

## 缺失数据

## 候选股价格覆盖
{"historical_available": 0, "historical_fetched": 0, "reused": 0, "missing_codes": [], "budget_seconds": 420, "note": "首板优先；历史价格为不复权日线，不能证明实际成交；实时快照仍为未独立核验估算"}

## 前两交易日首板后续跟踪
{"rows": 119, "prices_available": 119, "missing_archive_dates": [], "missing_price_codes": [], "budget_seconds": 300, "note": "按交易日追踪首板后第1/2个交易日，不推断成交或策略收益"}

## 市场交叉核验
{"trade_date": "2026-12-10", "status": "code_coverage_matched", "expected_count": 5583, "observed_count": 5583, "missing_codes": [], "unexpected_codes": [], "duplicate_codes": [], "unavailable_rosters": [], "exchanges": {"sh_main": {"expected": 1700, "observed": 1700, "missing_codes": []}, "sh_star": {"expected": 619, "observed": 619, "missing_codes": []}, "sz": {"expected": 2906, "observed": 2906, "missing_codes": []}, "bj": {"expected": 358, "observed": 358, "missing_codes": []}}, "all_market_verified": false, "note": "官方当前上市名单核对代码覆盖，不独立证明每只行情日期/收盘时点；停牌仍应保留且不能把缺失当平盘", "szse_turnover_check": {"status": "within_tolerance", "date_basis": "官方接口请求日期；返回表无独立日期列", "tolerance": 0.005, "official_yuan": 864298509359.59, "snapshot_yuan": 863444984413.0, "relative_difference": 0.000987534905298394}, "initial_missing_codes": [], "daily_supplement_codes": [], "archived_roster_sources": {"sh_main": "20261210T213740343101+0800/raw/official_roster_sh_main.json", "sh_star": "20261210T213740343101+0800/raw/official_roster_sh_star.json", "sz": "20261210T213740343101+0800/raw/official_roster_sz_retry1.json", "bj": "20261210T213740343101+0800/raw/official_roster_bj.json"}}

主观题材三问及新鲜度均待人工证据与评分；总分限制0–15。收益字段待验证买入与第三交易日行情后补充。

## 接口状态
- calendar: ok，行数=8797
- limit_up: ok，行数=59
- yesterday_pool: ok，行数=53
- broken: ok，行数=30
- limit_down: ok，行数=1
- official_szse_summary: error，行数=None
- official_szse_summary_retry: ok，行数=14
- price_600198: ok，行数=1
- price_600255: ok，行数=1
- price_600343: ok，行数=1
- price_600360: ok，行数=1
- price_600391: ok，行数=1
- price_600418: ok，行数=1
- price_600460: ok，行数=1
- price_600467: ok，行数=1
- price_600505: ok，行数=1
- price_600510: ok，行数=1
- price_600592: ok，行数=1
- price_600654: ok，行数=1
- price_600664: ok，行数=1
- price_600708: ok，行数=1
- price_600712: ok，行数=1
- price_600749: ok，行数=1
- price_600835: ok，行数=1
- price_600838: ok，行数=1
- price_600879: ok，行数=1
- price_600933: ok，行数=1
- price_600990: ok，行数=1
- price_603001: ok，行数=1
- price_603009: ok，行数=1
- price_603011: ok，行数=1
- price_603025: ok，行数=1
- price_603036: ok，行数=1
- price_603051: ok，行数=1
- price_603068: ok，行数=1
- price_603098: ok，行数=1
- price_603122: ok，行数=1
- price_603169: ok，行数=1
- price_603178: ok，行数=1
- price_603179: ok，行数=1
- price_603203: ok，行数=1
- price_603270: ok，行数=1
- price_603316: ok，行数=1
- price_603320: ok，行数=1
- price_603357: ok，行数=1
- price_603360: ok，行数=1
- price_603370: ok，行数=1
- price_603396: ok，行数=1
- price_603418: ok，行数=1
- price_603466: ok，行数=1
- price_603663: ok，行数=1
- price_603803: ok，行数=1
- price_603893: ok，行数=1
- price_603897: ok，行数=1
- price_603929: ok，行数=1
- price_603955: ok，行数=1
- price_603978: ok，行数=1
- price_603990: ok，行数=1
- price_605122: ok，行数=1
- price_605179: ok，行数=1
- price_605366: ok，行数=1
- price_605388: ok，行数=1
- index_sh000001: ok，行数=1
- index_sz399001: error，行数=None
- index_retry_sz399001: error，行数=None
- index_fallback_sz399001: ok，行数=1
- index_sz399006: ok，行数=1
- index_csi932000: error，行数=None
- index_retry_csi932000: error，行数=None
- index_official_csi932000: ok，行数=1
