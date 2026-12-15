# 2026-12-15 A股收盘复盘

状态：partial；抓取时间：2026-12-15T20:44:38.573807+08:00

采集范围：closing_snapshot；采集状态：partial；研究状态：limited

## 已验证数据（仅指公开接口指定日期返回值，不代表审计或可成交）
{"mainboard_limit_up_count": 37, "mainboard_height": 3.0, "first_board_candidates": 31, "all_day_one_word_excluded": 1, "one_word_unknown": 0, "broken_count": 27, "limit_down_count": 31, "indices": [{"name": "上证指数", "symbol": "sh000001", "date": "2026-12-15", "open": 3615.52, "close": 3627.56, "high": 3642.43, "low": 3615.52, "volume": 442483357, "amount": 649506498289.5}, {"name": "深证成指", "symbol": "sz399001", "date": "2026-12-15", "open": 10690.6, "close": 10771.87, "high": 10816.48, "low": 10637.37, "volume": 504930709, "amount": 702039323837.88}, {"name": "创业板指", "symbol": "sz399006", "date": "2026-12-15T00:00:00.000", "open": 2307.7, "close": 2329.16, "high": 2339.42, "low": 2289.03, "amount": 138083642.0}, {"name": "中证2000", "symbol": "csi932000", "date": "2026-12-15T00:00:00.000", "close": 2612.92, "source": "中证指数官网", "index_code": "932000"}]}

## 估算值
{"market": {"up": 2146, "down": 3260, "flat": 175, "turnover_yuan": 1359875449452.0, "records": 5581, "unknown_direction": 0, "unknown_amount": 0, "source": "新浪", "scope": "沪深北候选范围（以官方名单核验结果为准）", "note": "收盘后实时快照汇总；分页完整性和行情日期未获独立验证，可能含停牌平盘"}}

## 一进二
{"status": "observation_only", "denominator": 31, "promoted_count": 4, "broken_count": 4, "observation_rate": 0.12903225806451613, "verified_tradable_rate": null}

观察样本仅排除已知一字板，T字/短暂开板不保证成交。实际可交易晋级率与真实策略收益均缺失。

## 缺失数据
- 行情与官方名单代码覆盖不一致或无法核验，详见market_reconciliation
- 首板后续跟踪存在历史名单或价格缺失，详见followup

## 候选股价格覆盖
{"historical_available": 0, "historical_fetched": 0, "reused": 0, "missing_codes": [], "budget_seconds": 420, "note": "首板优先；历史价格为不复权日线，不能证明实际成交；实时快照仍为未独立核验估算"}

## 前两交易日首板后续跟踪
{"rows": 70, "prices_available": 66, "missing_archive_dates": [], "missing_price_codes": ["605068", "605099", "605258", "605378"], "budget_seconds": 300, "note": "按交易日追踪首板后第1/2个交易日，不推断成交或策略收益"}

## 市场交叉核验
{"trade_date": "2026-12-15", "status": "unavailable", "expected_count": null, "observed_count": 5581, "missing_codes": [], "unexpected_codes": null, "duplicate_codes": [], "unavailable_rosters": ["sh_main", "sh_star"], "exchanges": {"sz": {"expected": 2905, "observed": 2905, "missing_codes": []}, "bj": {"expected": 359, "observed": 359, "missing_codes": []}}, "all_market_verified": false, "note": "官方当前上市名单核对代码覆盖，不独立证明每只行情日期/收盘时点；停牌仍应保留且不能把缺失当平盘", "szse_turnover_check": {"status": "within_tolerance", "date_basis": "官方接口请求日期；返回表无独立日期列", "tolerance": 0.005, "official_yuan": 702797482313.53, "snapshot_yuan": 701994941732.0, "relative_difference": 0.0011419229603500517}, "initial_missing_codes": [], "daily_supplement_codes": [], "archived_roster_sources": {}}

主观题材三问及新鲜度均待人工证据与评分；总分限制0–15。收益字段待验证买入与第三交易日行情后补充。

## 接口状态
- calendar: ok，行数=8797
- limit_up: ok，行数=40
- yesterday_pool: ok，行数=50
- broken: ok，行数=28
- limit_down: ok，行数=31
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
- official_roster_bj: ok，行数=359
- official_szse_summary: ok，行数=14
- price_000409: ok，行数=1
- price_000521: ok，行数=1
- price_000525: ok，行数=1
- price_000533: ok，行数=1
- price_000572: ok，行数=1
- price_000759: ok，行数=1
- price_000818: ok，行数=1
- price_000993: ok，行数=1
- price_001201: ok，行数=1
- price_001212: ok，行数=1
- price_001219: ok，行数=1
- price_001221: ok，行数=1
- price_001230: ok，行数=1
- price_001232: ok，行数=1
- price_001259: ok，行数=1
- price_001338: ok，行数=1
- price_001896: ok，行数=1
- price_002010: ok，行数=1
- price_002045: ok，行数=1
- price_002086: ok，行数=1
- price_002099: ok，行数=1
- price_002162: ok，行数=1
- price_002191: ok，行数=1
- price_002248: ok，行数=1
- price_002364: ok，行数=1
- price_002432: ok，行数=1
- price_002467: ok，行数=1
- price_002599: ok，行数=1
- price_002623: ok，行数=1
- price_002838: ok，行数=1
- price_002992: ok，行数=1
- price_003032: ok，行数=1
- price_003039: ok，行数=1
- price_600126: ok，行数=1
- price_600127: ok，行数=1
- price_600149: ok，行数=1
- price_600173: ok，行数=1
- price_600223: ok，行数=1
- price_600356: ok，行数=1
- price_600376: ok，行数=1
- price_600396: ok，行数=1
- price_600467: ok，行数=1
- price_600475: ok，行数=1
- price_600571: ok，行数=1
- price_600576: ok，行数=1
- price_600682: ok，行数=1
- price_600706: ok，行数=1
- price_600719: ok，行数=1
- price_600726: ok，行数=1
- price_600821: ok，行数=1
- price_601086: ok，行数=1
- price_601633: ok，行数=1
- price_603091: ok，行数=1
- price_603103: ok，行数=1
- price_603112: ok，行数=1
- price_603158: ok，行数=1
- price_603169: ok，行数=1
- price_603307: ok，行数=1
- price_603448: ok，行数=1
- price_603595: ok，行数=1
- price_603667: ok，行数=1
- price_603696: ok，行数=1
- price_603755: ok，行数=1
- price_603915: ok，行数=1
- price_603991: ok，行数=1
- price_605011: ok，行数=1
- index_sh000001: ok，行数=1
- index_sz399001: ok，行数=1
- index_sz399006: error，行数=None
- index_retry_sz399006: error，行数=None
- index_fallback_sz399006: ok，行数=1
- index_csi932000: error，行数=None
- index_retry_csi932000: error，行数=None
- index_official_csi932000: ok，行数=1
