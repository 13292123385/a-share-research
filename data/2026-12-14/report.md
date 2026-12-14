# 2026-12-14 A股收盘复盘

状态：complete_with_limitations；抓取时间：2026-12-14T21:06:50.578406+08:00

采集范围：closing_snapshot；采集状态：complete；研究状态：limited

## 已验证数据（仅指公开接口指定日期返回值，不代表审计或可成交）
{"mainboard_limit_up_count": 46, "mainboard_height": 6.0, "first_board_candidates": 32, "all_day_one_word_excluded": 6, "one_word_unknown": 0, "broken_count": 38, "limit_down_count": 6, "indices": [{"name": "上证指数", "symbol": "sh000001", "date": "2026-12-14", "open": 3630.06, "close": 3632.59, "high": 3648.41, "low": 3622.7, "volume": 517912118, "amount": 714433498461.6}, {"name": "深证成指", "symbol": "sz399001", "date": "2026-12-14", "open": 10753.41, "close": 10748.88, "high": 10859.45, "low": 10681.53, "volume": 584412734, "amount": 775112689866.74}, {"name": "创业板指", "symbol": "sz399006", "date": "2026-12-14", "open": 2333.09, "close": 2322.64, "high": 2352.91, "low": 2303.17, "volume": 161471360, "amount": 336521891522.19}, {"name": "中证2000", "symbol": "csi932000", "date": "2026-12-14", "open": 2620.12, "close": 2622.41, "high": 2643.89, "low": 2595.75, "volume": 294750938, "amount": 311098819084.0}]}

## 估算值
{"market": {"up": 3743, "down": 1673, "flat": 166, "turnover_yuan": 1498965533203.0, "records": 5582, "unknown_direction": 0, "unknown_amount": 0, "source": "新浪", "scope": "沪深北候选范围（以官方名单核验结果为准）", "note": "收盘后实时快照汇总；分页完整性和行情日期未获独立验证，可能含停牌平盘"}}

## 一进二
{"status": "observation_only", "denominator": 33, "promoted_count": 5, "broken_count": 5, "observation_rate": 0.15151515151515152, "verified_tradable_rate": null}

观察样本仅排除已知一字板，T字/短暂开板不保证成交。实际可交易晋级率与真实策略收益均缺失。

## 缺失数据
- 首板后续跟踪存在历史名单或价格缺失，详见followup

## 候选股价格覆盖
{"historical_available": 0, "historical_fetched": 0, "reused": 0, "missing_codes": [], "budget_seconds": 420, "note": "首板优先；历史价格为不复权日线，不能证明实际成交；实时快照仍为未独立核验估算"}

## 前两交易日首板后续跟踪
{"rows": 80, "prices_available": 66, "missing_archive_dates": [], "missing_price_codes": ["603112", "603166", "603185", "603191", "603324", "603696", "603755", "603890", "603991", "605011", "605179", "605258", "605378", "605577"], "budget_seconds": 300, "note": "按交易日追踪首板后第1/2个交易日，不推断成交或策略收益"}

## 市场交叉核验
{"trade_date": "2026-12-14", "status": "code_coverage_matched", "expected_count": 5582, "observed_count": 5582, "missing_codes": [], "unexpected_codes": [], "duplicate_codes": [], "unavailable_rosters": [], "exchanges": {"sh_main": {"expected": 1700, "observed": 1700, "missing_codes": []}, "sh_star": {"expected": 618, "observed": 618, "missing_codes": []}, "sz": {"expected": 2905, "observed": 2905, "missing_codes": []}, "bj": {"expected": 359, "observed": 359, "missing_codes": []}}, "all_market_verified": false, "note": "官方当前上市名单核对代码覆盖，不独立证明每只行情日期/收盘时点；停牌仍应保留且不能把缺失当平盘", "szse_turnover_check": {"status": "within_tolerance", "date_basis": "官方接口请求日期；返回表无独立日期列", "tolerance": 0.005, "official_yuan": 776120412495.94, "snapshot_yuan": 775071711609.0, "relative_difference": 0.001351209000633555}, "initial_missing_codes": ["689009"], "daily_supplement_codes": ["689009"], "archived_roster_sources": {}}

主观题材三问及新鲜度均待人工证据与评分；总分限制0–15。收益字段待验证买入与第三交易日行情后补充。

## 接口状态
- calendar: ok，行数=8797
- limit_up: ok，行数=50
- yesterday_pool: ok，行数=57
- broken: ok，行数=42
- limit_down: ok，行数=6
- spot: error，行数=None
- spot_fallback: ok，行数=5581
- official_roster_sh_main: ok，行数=1700
- official_roster_sh_star: ok，行数=618
- official_roster_sz: error，行数=None
- official_roster_sz_retry1: ok，行数=2905
- official_roster_bj: ok，行数=359
- official_szse_summary: ok，行数=14
- market_quote_689009: ok，行数=1
- price_000030: ok，行数=1
- price_000409: ok，行数=1
- price_000430: ok，行数=1
- price_000521: ok，行数=1
- price_000525: ok，行数=1
- price_000530: ok，行数=1
- price_000668: ok，行数=1
- price_000759: ok，行数=1
- price_000799: ok，行数=1
- price_000812: ok，行数=1
- price_000818: ok，行数=1
- price_000910: ok，行数=1
- price_000978: ok，行数=1
- price_001219: ok，行数=1
- price_001221: ok，行数=1
- price_001230: ok，行数=1
- price_001338: ok，行数=1
- price_002045: ok，行数=1
- price_002059: ok，行数=1
- price_002066: ok，行数=1
- price_002099: ok，行数=1
- price_002104: ok，行数=1
- price_002123: ok，行数=1
- price_002148: ok，行数=1
- price_002162: ok，行数=1
- price_002191: ok，行数=1
- price_002248: ok，行数=1
- price_002354: ok，行数=1
- price_002406: ok，行数=1
- price_002432: ok，行数=1
- price_002570: ok，行数=1
- price_002579: ok，行数=1
- price_002599: ok，行数=1
- price_002612: ok，行数=1
- price_002623: ok，行数=1
- price_002631: ok，行数=1
- price_002642: ok，行数=1
- price_002685: ok，行数=1
- price_002696: ok，行数=1
- price_002811: ok，行数=1
- price_002868: ok，行数=1
- price_003004: ok，行数=1
- price_003032: ok，行数=1
- price_003039: ok，行数=1
- price_600126: ok，行数=1
- price_600127: ok，行数=1
- price_600149: ok，行数=1
- price_600185: ok，行数=1
- price_600356: ok，行数=1
- price_600381: ok，行数=1
- price_600396: ok，行数=1
- price_600467: ok，行数=1
- price_600571: ok，行数=1
- price_600622: ok，行数=1
- price_600658: ok，行数=1
- price_600682: ok，行数=1
- price_600702: ok，行数=1
- price_600706: ok，行数=1
- price_600712: ok，行数=1
- price_600719: ok，行数=1
- price_600797: ok，行数=1
- price_600983: ok，行数=1
- price_601086: ok，行数=1
- price_603027: ok，行数=1
- price_603091: ok，行数=1
- price_603103: ok，行数=1
- index_sh000001: ok，行数=1
- index_sz399001: ok，行数=1
- index_sz399006: ok，行数=1
- index_csi932000: ok，行数=1
