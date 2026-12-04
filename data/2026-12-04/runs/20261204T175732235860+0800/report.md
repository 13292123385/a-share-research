# 2026-12-04 A股收盘复盘

状态：partial；抓取时间：2026-12-04T17:57:32.235860+08:00

采集范围：closing_snapshot；采集状态：partial；研究状态：limited

## 已验证数据（仅指公开接口指定日期返回值，不代表审计或可成交）
{"mainboard_limit_up_count": 32, "mainboard_height": 3.0, "first_board_candidates": 23, "all_day_one_word_excluded": 5, "one_word_unknown": 0, "broken_count": 25, "limit_down_count": 57, "indices": [{"name": "上证指数", "symbol": "sh000001", "date": "2026-12-04T00:00:00.000", "open": 3685.62, "close": 3618.69, "high": 3685.62, "low": 3607.62, "amount": 538890760.0}, {"name": "深证成指", "symbol": "sz399001", "date": "2026-12-04T00:00:00.000", "open": 11090.49, "close": 10701.06, "high": 11147.61, "low": 10701.06, "amount": 710847894.0}, {"name": "创业板指", "symbol": "sz399006", "date": "2026-12-04T00:00:00.000", "open": 2483.87, "close": 2354.09, "high": 2502.82, "low": 2354.09, "amount": 210440288.0}]}

## 估算值
{"market": {"up": 460, "down": 5095, "flat": 26, "turnover_yuan": 2039725548593.0, "records": 5581, "unknown_direction": 0, "unknown_amount": 0, "source": "新浪", "scope": "沪深北候选范围（以官方名单核验结果为准）", "note": "收盘后实时快照汇总；分页完整性和行情日期未获独立验证，可能含停牌平盘"}}

## 一进二
{"status": "observation_only", "denominator": 55, "promoted_count": 3, "broken_count": 6, "observation_rate": 0.05454545454545454, "verified_tradable_rate": null}

观察样本仅排除已知一字板，T字/短暂开板不保证成交。实际可交易晋级率与真实策略收益均缺失。

## 缺失数据
- 行情与官方名单代码覆盖不一致或无法核验，详见market_reconciliation
- 首板后续跟踪存在历史名单或价格缺失，详见followup
- 中证2000指定日期收盘值

## 候选股价格覆盖
{"historical_available": 0, "historical_fetched": 0, "reused": 0, "missing_codes": [], "budget_seconds": 420, "note": "首板优先；历史价格为不复权日线，不能证明实际成交；实时快照仍为未独立核验估算"}

## 前两交易日首板后续跟踪
{"rows": 122, "prices_available": 68, "missing_archive_dates": [], "missing_price_codes": ["003017", "003029", "003040", "003042", "600198", "600212", "600328", "600378", "600410", "600470", "600500", "600510", "600560", "600579", "600601", "600605", "600611", "600722", "600728", "600810", "600839", "600892", "601678", "601869", "603011", "603029", "603051", "603080", "603097", "603109", "603169", "603206", "603227", "603232", "603270", "603366", "603386", "603496", "603583", "603595", "603687", "603706", "603708", "603738", "603823", "603880", "603881", "603887", "603958", "603977", "605128", "605198", "605289", "605580"], "budget_seconds": 300, "note": "按交易日追踪首板后第1/2个交易日，不推断成交或策略收益"}

## 市场交叉核验
{"trade_date": "2026-12-04", "status": "unavailable", "expected_count": null, "observed_count": 5581, "missing_codes": [], "unexpected_codes": null, "duplicate_codes": [], "unavailable_rosters": ["sh_main", "sh_star"], "exchanges": {"sz": {"expected": 2905, "observed": 2905, "missing_codes": []}, "bj": {"expected": 358, "observed": 358, "missing_codes": []}}, "all_market_verified": false, "note": "官方当前上市名单核对代码覆盖，不独立证明每只行情日期/收盘时点；停牌仍应保留且不能把缺失当平盘", "szse_turnover_check": {"status": "within_tolerance", "date_basis": "官方接口请求日期；返回表无独立日期列", "tolerance": 0.005, "official_yuan": 1090249895129.53, "snapshot_yuan": 1089062024170.0, "relative_difference": 0.001089540081440596}, "initial_missing_codes": [], "daily_supplement_codes": [], "archived_roster_sources": {}}

主观题材三问及新鲜度均待人工证据与评分；总分限制0–15。收益字段待验证买入与第三交易日行情后补充。

## 接口状态
- calendar: ok，行数=8797
- limit_up: ok，行数=37
- yesterday_pool: ok，行数=89
- broken: ok，行数=27
- limit_down: ok，行数=57
- spot: error，行数=None
- spot_fallback: ok，行数=5581
- official_roster_sh_main: error，行数=None
- official_roster_sh_main_retry1: error，行数=None
- official_roster_sh_main_retry2: error，行数=None
- official_roster_sh_star: error，行数=None
- official_roster_sh_star_retry1: error，行数=None
- official_roster_sh_star_retry2: error，行数=None
- official_roster_sz: error，行数=None
- official_roster_sz_retry1: ok，行数=2905
- official_roster_bj: ok，行数=358
- official_szse_summary: ok，行数=14
- price_000034: ok，行数=1
- price_000062: ok，行数=1
- price_000409: ok，行数=1
- price_000536: ok，行数=1
- price_000545: ok，行数=1
- price_000555: ok，行数=1
- price_000564: ok，行数=1
- price_000668: ok，行数=1
- price_000682: ok，行数=1
- price_000691: ok，行数=1
- price_000721: ok，行数=1
- price_000788: ok，行数=1
- price_000860: ok，行数=1
- price_000925: ok，行数=1
- price_000988: ok，行数=1
- price_001223: ok，行数=1
- price_001255: ok，行数=1
- price_001268: ok，行数=1
- price_001308: ok，行数=1
- price_001322: ok，行数=1
- price_001358: ok，行数=1
- price_002017: ok，行数=1
- price_002026: ok，行数=1
- price_002037: ok，行数=1
- price_002046: ok，行数=1
- price_002054: ok，行数=1
- price_002058: ok，行数=1
- price_002065: ok，行数=1
- price_002069: ok，行数=1
- price_002076: ok，行数=1
- price_002086: ok，行数=1
- price_002093: ok，行数=1
- price_002096: ok，行数=1
- price_002104: ok，行数=1
- price_002131: ok，行数=1
- price_002152: ok，行数=1
- price_002183: ok，行数=1
- price_002226: ok，行数=1
- price_002232: ok，行数=1
- price_002246: ok，行数=1
- price_002265: ok，行数=1
- price_002268: ok，行数=1
- price_002274: ok，行数=1
- price_002316: ok，行数=1
- price_002331: ok，行数=1
- price_002383: ok，行数=1
- price_002388: ok，行数=1
- price_002407: ok，行数=1
- price_002436: ok，行数=1
- price_002439: ok，行数=1
- price_002443: ok，行数=1
- price_002527: ok，行数=1
- price_002549: ok，行数=1
- price_002565: ok，行数=1
- price_002642: ok，行数=1
- price_002724: ok，行数=1
- price_002767: ok，行数=1
- price_002783: ok，行数=1
- price_002792: ok，行数=1
- price_002809: ok，行数=1
- price_002889: ok，行数=1
- price_002909: ok，行数=1
- price_002915: ok，行数=1
- price_002930: ok，行数=1
- price_002947: ok，行数=1
- price_002971: ok，行数=1
- price_003002: ok，行数=1
- price_003007: ok，行数=1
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
