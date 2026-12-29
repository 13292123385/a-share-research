# 2026-12-29 A股收盘复盘

状态：complete；抓取时间：2026-12-29T19:09:26.173939+08:00

采集范围：closing_snapshot；采集状态：complete；研究状态：available

## 已验证数据（仅指公开接口指定日期返回值，不代表审计或可成交）
{"mainboard_limit_up_count": 52, "mainboard_height": 4.0, "first_board_candidates": 45, "all_day_one_word_excluded": 1, "one_word_unknown": 0, "broken_count": 12, "limit_down_count": 15, "indices": [{"name": "上证指数", "symbol": "sh000001", "date": "2026-12-29T00:00:00.000", "open": 3554.26, "close": 3562.5, "high": 3568.85, "low": 3547.26, "amount": 400978698.0}, {"name": "深证成指", "symbol": "sz399001", "date": "2026-12-29T00:00:00.000", "open": 10290.12, "close": 10317.81, "high": 10388.24, "low": 10236.56, "amount": 483071637.0}, {"name": "创业板指", "symbol": "sz399006", "date": "2026-12-29T00:00:00.000", "open": 2201.02, "close": 2199.48, "high": 2229.39, "low": 2181.91, "amount": 131451701.0}, {"name": "中证2000", "symbol": "csi932000", "date": "2026-12-29T00:00:00.000", "close": 2495.75, "source": "中证指数官网", "index_code": "932000"}]}

## 估算值
{"market": {"up": 3472, "down": 1954, "flat": 159, "turnover_yuan": 1171591934348.0, "records": 5585, "unknown_direction": 0, "unknown_amount": 0, "source": "新浪", "scope": "沪深北候选范围（以官方名单核验结果为准）", "note": "收盘后实时快照汇总；分页完整性和行情日期未获独立验证，可能含停牌平盘"}}

## 一进二
{"status": "observation_only", "denominator": 34, "promoted_count": 6, "broken_count": 0, "observation_rate": 0.17647058823529413, "verified_tradable_rate": null}

观察样本仅排除已知一字板，T字/短暂开板不保证成交。实际可交易晋级率与真实策略收益均缺失。

## 缺失数据

## 候选股价格覆盖
{"historical_available": 0, "historical_fetched": 0, "reused": 0, "missing_codes": [], "budget_seconds": 420, "note": "首板优先；历史价格为不复权日线，不能证明实际成交；实时快照仍为未独立核验估算"}

## 前两交易日首板后续跟踪
{"rows": 51, "prices_available": 51, "missing_archive_dates": [], "missing_price_codes": [], "budget_seconds": 300, "note": "按交易日追踪首板后第1/2个交易日，不推断成交或策略收益"}

## 市场交叉核验
{"trade_date": "2026-12-29", "status": "code_coverage_matched", "expected_count": 5585, "observed_count": 5585, "missing_codes": [], "unexpected_codes": [], "duplicate_codes": [], "unavailable_rosters": [], "exchanges": {"sh_main": {"expected": 1700, "observed": 1700, "missing_codes": []}, "sh_star": {"expected": 619, "observed": 619, "missing_codes": []}, "sz": {"expected": 2906, "observed": 2906, "missing_codes": []}, "bj": {"expected": 360, "observed": 360, "missing_codes": []}}, "all_market_verified": false, "note": "官方当前上市名单核对代码覆盖，不独立证明每只行情日期/收盘时点；停牌仍应保留且不能把缺失当平盘", "szse_turnover_check": {"status": "within_tolerance", "date_basis": "官方接口请求日期；返回表无独立日期列", "tolerance": 0.005, "official_yuan": 637280545564.62, "snapshot_yuan": 636357479517.0, "relative_difference": 0.0014484453574558343}, "initial_missing_codes": ["689009"], "daily_supplement_codes": ["689009"], "archived_roster_sources": {}}

主观题材三问及新鲜度均待人工证据与评分；总分限制0–15。收益字段待验证买入与第三交易日行情后补充。

## 接口状态
- calendar: ok，行数=9040
- limit_up: ok，行数=60
- yesterday_pool: ok，行数=44
- broken: ok，行数=15
- limit_down: ok，行数=15
- spot: error，行数=None
- spot_fallback: ok，行数=5584
- official_roster_sh_main: ok，行数=1700
- official_roster_sh_star: ok，行数=619
- official_roster_sz: error，行数=None
- official_roster_sz_retry1: ok，行数=2906
- official_roster_bj: ok，行数=360
- official_szse_summary: ok，行数=14
- market_quote_689009: ok，行数=1
- price_000555: ok，行数=1
- price_000695: ok，行数=1
- price_000837: ok，行数=1
- price_000890: ok，行数=1
- price_000908: ok，行数=1
- price_001332: ok，行数=1
- price_002012: ok，行数=1
- price_002045: ok，行数=1
- price_002235: ok，行数=1
- price_002255: ok，行数=1
- price_002439: ok，行数=1
- price_002474: ok，行数=1
- price_002487: ok，行数=1
- price_002491: ok，行数=1
- price_002520: ok，行数=1
- price_002522: ok，行数=1
- price_002579: ok，行数=1
- price_002633: ok，行数=1
- price_002645: ok，行数=1
- price_002702: ok，行数=1
- price_002785: ok，行数=1
- price_002882: ok，行数=1
- price_002889: ok，行数=1
- price_003016: ok，行数=1
- price_003036: ok，行数=1
- price_600058: ok，行数=1
- price_600105: ok，行数=1
- price_600120: ok，行数=1
- price_600135: ok，行数=1
- price_600152: ok，行数=1
- price_600234: ok，行数=1
- price_600241: ok，行数=1
- price_600371: ok，行数=1
- price_600392: ok，行数=1
- price_600665: ok，行数=1
- price_600868: ok，行数=1
- price_603026: ok，行数=1
- price_603115: ok，行数=1
- price_603138: ok，行数=1
- price_603169: ok，行数=1
- price_603232: ok，行数=1
- price_603256: ok，行数=1
- price_603261: ok，行数=1
- price_603595: ok，行数=1
- price_603826: ok，行数=1
- price_603906: ok，行数=1
- price_603969: ok，行数=1
- price_603976: ok，行数=1
- price_605006: ok，行数=1
- price_605011: ok，行数=1
- price_605566: ok，行数=1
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
