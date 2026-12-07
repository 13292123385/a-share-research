# 2026-12-07 A股收盘复盘

状态：complete_with_limitations；抓取时间：2026-12-07T19:40:52.568384+08:00

采集范围：closing_snapshot；采集状态：complete；研究状态：limited

## 已验证数据（仅指公开接口指定日期返回值，不代表审计或可成交）
{"mainboard_limit_up_count": 47, "mainboard_height": 4.0, "first_board_candidates": 37, "all_day_one_word_excluded": 3, "one_word_unknown": 0, "broken_count": 22, "limit_down_count": 41, "indices": [{"name": "上证指数", "symbol": "sh000001", "date": "2026-12-07T00:00:00.000", "open": 3606.14, "close": 3600.62, "high": 3622.4, "low": 3578.0, "amount": 455226318.0}, {"name": "深证成指", "symbol": "sz399001", "date": "2026-12-07T00:00:00.000", "open": 10605.19, "close": 10599.24, "high": 10741.21, "low": 10517.69, "amount": 579843106.0}, {"name": "创业板指", "symbol": "sz399006", "date": "2026-12-07T00:00:00.000", "open": 2324.06, "close": 2301.07, "high": 2358.12, "low": 2275.26, "amount": 161934544.0}, {"name": "中证2000", "symbol": "csi932000", "date": "2026-12-07T00:00:00.000", "close": 2482.58, "source": "中证指数官网", "index_code": "932000"}]}

## 估算值
{"market": {"up": 1556, "down": 3887, "flat": 139, "turnover_yuan": 1585116594409.0, "records": 5582, "unknown_direction": 0, "unknown_amount": 0, "source": "新浪", "scope": "沪深北候选范围（以官方名单核验结果为准）", "note": "收盘后实时快照汇总；分页完整性和行情日期未获独立验证，可能含停牌平盘"}}

## 一进二
{"status": "observation_only", "denominator": 21, "promoted_count": 3, "broken_count": 4, "observation_rate": 0.14285714285714285, "verified_tradable_rate": null}

观察样本仅排除已知一字板，T字/短暂开板不保证成交。实际可交易晋级率与真实策略收益均缺失。

## 缺失数据
- 首板后续跟踪存在历史名单或价格缺失，详见followup

## 候选股价格覆盖
{"historical_available": 0, "historical_fetched": 0, "reused": 0, "missing_codes": [], "budget_seconds": 420, "note": "首板优先；历史价格为不复权日线，不能证明实际成交；实时快照仍为未独立核验估算"}

## 前两交易日首板后续跟踪
{"rows": 84, "prices_available": 72, "missing_archive_dates": [], "missing_price_codes": ["603029", "603038", "603169", "603227", "603738", "603823", "603838", "603919", "603977", "605018", "605198", "605289"], "budget_seconds": 300, "note": "按交易日追踪首板后第1/2个交易日，不推断成交或策略收益"}

## 市场交叉核验
{"trade_date": "2026-12-07", "status": "code_coverage_matched", "expected_count": 5582, "observed_count": 5582, "missing_codes": [], "unexpected_codes": [], "duplicate_codes": [], "unavailable_rosters": [], "exchanges": {"sh_main": {"expected": 1700, "observed": 1700, "missing_codes": []}, "sh_star": {"expected": 619, "observed": 619, "missing_codes": []}, "sz": {"expected": 2905, "observed": 2905, "missing_codes": []}, "bj": {"expected": 358, "observed": 358, "missing_codes": []}}, "all_market_verified": false, "note": "官方当前上市名单核对代码覆盖，不独立证明每只行情日期/收盘时点；停牌仍应保留且不能把缺失当平盘", "szse_turnover_check": {"status": "within_tolerance", "date_basis": "官方接口请求日期；返回表无独立日期列", "tolerance": 0.005, "official_yuan": 841756467814.21, "snapshot_yuan": 841057692161.0, "relative_difference": 0.0008301399275546673}, "initial_missing_codes": ["689009"], "daily_supplement_codes": ["689009"], "archived_roster_sources": {}}

主观题材三问及新鲜度均待人工证据与评分；总分限制0–15。收益字段待验证买入与第三交易日行情后补充。

## 接口状态
- calendar: ok，行数=8797
- limit_up: ok，行数=51
- yesterday_pool: ok，行数=37
- broken: ok，行数=23
- limit_down: ok，行数=42
- spot: error，行数=None
- spot_fallback: ok，行数=5581
- official_roster_sh_main: ok，行数=1700
- official_roster_sh_star: ok，行数=619
- official_roster_sz: error，行数=None
- official_roster_sz_retry1: ok，行数=2905
- official_roster_bj: ok，行数=358
- official_szse_summary: ok，行数=14
- market_quote_689009: ok，行数=1
- price_000066: ok，行数=1
- price_000417: ok，行数=1
- price_000521: ok，行数=1
- price_000545: ok，行数=1
- price_000555: ok，行数=1
- price_000564: ok，行数=1
- price_000628: ok，行数=1
- price_000668: ok，行数=1
- price_000691: ok，行数=1
- price_000788: ok，行数=1
- price_001223: ok，行数=1
- price_001255: ok，行数=1
- price_001308: ok，行数=1
- price_001322: ok，行数=1
- price_001358: ok，行数=1
- price_002017: ok，行数=1
- price_002026: ok，行数=1
- price_002037: ok，行数=1
- price_002042: ok，行数=1
- price_002046: ok，行数=1
- price_002054: ok，行数=1
- price_002058: ok，行数=1
- price_002069: ok，行数=1
- price_002076: ok，行数=1
- price_002086: ok，行数=1
- price_002093: ok，行数=1
- price_002096: ok，行数=1
- price_002104: ok，行数=1
- price_002131: ok，行数=1
- price_002152: ok，行数=1
- price_002226: ok，行数=1
- price_002232: ok，行数=1
- price_002246: ok，行数=1
- price_002265: ok，行数=1
- price_002268: ok，行数=1
- price_002274: ok，行数=1
- price_002298: ok，行数=1
- price_002316: ok，行数=1
- price_002383: ok，行数=1
- price_002407: ok，行数=1
- price_002549: ok，行数=1
- price_002783: ok，行数=1
- price_002809: ok，行数=1
- price_002855: ok，行数=1
- price_002889: ok，行数=1
- price_002909: ok，行数=1
- price_002915: ok，行数=1
- price_002959: ok，行数=1
- price_002971: ok，行数=1
- price_003002: ok，行数=1
- price_003017: ok，行数=1
- price_003029: ok，行数=1
- price_003040: ok，行数=1
- price_003042: ok，行数=1
- price_600120: ok，行数=1
- price_600156: ok，行数=1
- price_600171: ok，行数=1
- price_600212: ok，行数=1
- price_600328: ok，行数=1
- price_600371: ok，行数=1
- price_600378: ok，行数=1
- price_600410: ok，行数=1
- price_600470: ok，行数=1
- price_600500: ok，行数=1
- price_600560: ok，行数=1
- price_600571: ok，行数=1
- price_600579: ok，行数=1
- price_600722: ok，行数=1
- price_600810: ok，行数=1
- price_600839: ok，行数=1
- price_600895: ok，行数=1
- price_601678: ok，行数=1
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
