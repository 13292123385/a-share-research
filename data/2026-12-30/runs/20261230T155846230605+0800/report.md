# 2026-12-30 A股收盘复盘

状态：partial；抓取时间：2026-12-30T15:58:46.230605+08:00

采集范围：closing_snapshot；采集状态：partial；研究状态：limited

## 已验证数据（仅指公开接口指定日期返回值，不代表审计或可成交）
{"mainboard_limit_up_count": 38, "mainboard_height": 3.0, "first_board_candidates": 31, "all_day_one_word_excluded": 3, "one_word_unknown": 0, "broken_count": 17, "limit_down_count": 47, "indices": [{"name": "上证指数", "symbol": "sh000001", "date": "2026-12-30", "open": 3553.1, "close": 3583.57, "high": 3591.59, "low": 3552.05, "volume": 441883803, "amount": 571047234441.4}, {"name": "深证成指", "symbol": "sz399001", "date": "2026-12-30", "open": 10274.22, "close": 10324.18, "high": 10399.41, "low": 10220.18, "volume": 542339691, "amount": 679158683705.75}, {"name": "创业板指", "symbol": "sz399006", "date": "2026-12-30", "open": 2190.06, "close": 2195.34, "high": 2217.32, "low": 2172.84, "volume": 149984450, "amount": 290886265805.15}]}

## 估算值
{"market": {"up": 1365, "down": 4131, "flat": 89, "turnover_yuan": 1257632677490.0, "records": 5585, "unknown_direction": 0, "unknown_amount": 0, "source": "新浪", "scope": "沪深北候选范围（以官方名单核验结果为准）", "note": "收盘后实时快照汇总；分页完整性和行情日期未获独立验证，可能含停牌平盘"}}

## 一进二
{"status": "observation_only", "denominator": 43, "promoted_count": 4, "broken_count": 2, "observation_rate": 0.09302325581395349, "verified_tradable_rate": null}

观察样本仅排除已知一字板，T字/短暂开板不保证成交。实际可交易晋级率与真实策略收益均缺失。

## 缺失数据
- 深圳A股成交额交叉核验未通过或不可比较
- 首板后续跟踪存在历史名单或价格缺失，详见followup
- 中证2000指定日期收盘值

## 候选股价格覆盖
{"historical_available": 0, "historical_fetched": 0, "reused": 0, "missing_codes": [], "budget_seconds": 420, "note": "首板优先；历史价格为不复权日线，不能证明实际成交；实时快照仍为未独立核验估算"}

## 前两交易日首板后续跟踪
{"rows": 80, "prices_available": 0, "missing_archive_dates": [], "missing_price_codes": ["000032", "000066", "000402", "000555", "000590", "000695", "000721", "000795", "000837", "000888", "000890", "000908", "001332", "002045", "002048", "002072", "002197", "002255", "002396", "002439", "002487", "002491", "002520", "002522", "002553", "002579", "002583", "002593", "002633", "002657", "002708", "002735", "002785", "002819", "002829", "002912", "002935", "002989", "003004", "003016", "003023", "003029", "003033", "003036", "600105", "600135", "600234", "600241", "600271", "600371", "600444", "600665", "600706", "601579", "601858", "603026", "603052", "603065", "603115", "603166", "603169", "603256", "603261", "603270", "603370", "603496", "603595", "603826", "603897", "603926", "603969", "603976", "605006", "605011", "605179", "605188", "605255", "605288", "605398", "605566"], "budget_seconds": 300, "note": "按交易日追踪首板后第1/2个交易日，不推断成交或策略收益"}

## 市场交叉核验
{"trade_date": "2026-12-30", "status": "code_coverage_matched", "expected_count": 5585, "observed_count": 5585, "missing_codes": [], "unexpected_codes": [], "duplicate_codes": [], "unavailable_rosters": [], "exchanges": {"sh_main": {"expected": 1700, "observed": 1700, "missing_codes": []}, "sh_star": {"expected": 619, "observed": 619, "missing_codes": []}, "sz": {"expected": 2906, "observed": 2906, "missing_codes": []}, "bj": {"expected": 360, "observed": 360, "missing_codes": []}}, "all_market_verified": false, "note": "官方当前上市名单核对代码覆盖，不独立证明每只行情日期/收盘时点；停牌仍应保留且不能把缺失当平盘", "szse_turnover_check": {"status": "not_comparable", "date_basis": "官方接口请求日期；返回表无独立日期列", "tolerance": 0.005}, "initial_missing_codes": ["689009"], "daily_supplement_codes": ["689009"], "archived_roster_sources": {}}

主观题材三问及新鲜度均待人工证据与评分；总分限制0–15。收益字段待验证买入与第三交易日行情后补充。

## 接口状态
- calendar: ok，行数=9040
- limit_up: ok，行数=41
- yesterday_pool: ok，行数=60
- broken: ok，行数=18
- limit_down: ok，行数=47
- spot: error，行数=None
- spot_fallback: ok，行数=5584
- official_roster_sh_main: ok，行数=1700
- official_roster_sh_star: ok，行数=619
- official_roster_sz: error，行数=None
- official_roster_sz_retry1: ok，行数=2906
- official_roster_bj: error，行数=None
- official_roster_bj_retry1: ok，行数=360
- official_szse_summary: error，行数=None
- official_szse_summary_retry: ok，行数=1
- market_quote_689009: ok，行数=1
- price_000032: empty_unverified，行数=0
- price_000066: empty_unverified，行数=0
- price_000402: empty_unverified，行数=0
- price_000555: empty_unverified，行数=0
- price_000590: empty_unverified，行数=0
- price_000695: empty_unverified，行数=0
- price_000721: empty_unverified，行数=0
- price_000795: empty_unverified，行数=0
- price_000837: empty_unverified，行数=0
- price_000888: empty_unverified，行数=0
- price_000890: empty_unverified，行数=0
- price_000908: empty_unverified，行数=0
- price_001332: empty_unverified，行数=0
- price_002045: empty_unverified，行数=0
- price_002048: empty_unverified，行数=0
- price_002072: empty_unverified，行数=0
- price_002197: empty_unverified，行数=0
- price_002255: empty_unverified，行数=0
- price_002396: empty_unverified，行数=0
- price_002439: empty_unverified，行数=0
- price_002487: empty_unverified，行数=0
- price_002491: empty_unverified，行数=0
- price_002520: empty_unverified，行数=0
- price_002522: empty_unverified，行数=0
- price_002553: empty_unverified，行数=0
- price_002579: empty_unverified，行数=0
- price_002583: empty_unverified，行数=0
- price_002593: empty_unverified，行数=0
- price_002633: empty_unverified，行数=0
- price_002657: empty_unverified，行数=0
- price_002708: empty_unverified，行数=0
- price_002735: empty_unverified，行数=0
- price_002785: empty_unverified，行数=0
- price_002819: empty_unverified，行数=0
- price_002829: empty_unverified，行数=0
- price_002912: empty_unverified，行数=0
- price_002935: empty_unverified，行数=0
- price_002989: empty_unverified，行数=0
- price_003004: empty_unverified，行数=0
- price_003016: empty_unverified，行数=0
- price_003023: empty_unverified，行数=0
- price_003029: empty_unverified，行数=0
- price_003033: empty_unverified，行数=0
- price_003036: empty_unverified，行数=0
- price_600105: empty_unverified，行数=0
- price_600135: empty_unverified，行数=0
- price_600234: empty_unverified，行数=0
- price_600241: empty_unverified，行数=0
- price_600271: empty_unverified，行数=0
- price_600371: empty_unverified，行数=0
- price_600444: empty_unverified，行数=0
- price_600665: empty_unverified，行数=0
- price_600706: empty_unverified，行数=0
- price_601579: empty_unverified，行数=0
- price_601858: empty_unverified，行数=0
- price_603026: empty_unverified，行数=0
- price_603052: empty_unverified，行数=0
- price_603065: empty_unverified，行数=0
- price_603115: empty_unverified，行数=0
- price_603166: empty_unverified，行数=0
- price_603169: empty_unverified，行数=0
- price_603256: empty_unverified，行数=0
- price_603261: empty_unverified，行数=0
- price_603270: empty_unverified，行数=0
- index_sh000001: ok，行数=1
- index_sz399001: ok，行数=1
- index_sz399006: error，行数=None
- index_retry_sz399006: ok，行数=1
- index_csi932000: error，行数=None
- index_retry_csi932000: error，行数=None
- index_official_csi932000: error，行数=None
