# 2026-12-28 A股收盘复盘

状态：partial；抓取时间：2026-12-28T16:19:03.478966+08:00

采集范围：closing_snapshot；采集状态：partial；研究状态：limited

## 已验证数据（仅指公开接口指定日期返回值，不代表审计或可成交）
{"mainboard_limit_up_count": 41, "mainboard_height": 3.0, "first_board_candidates": 35, "all_day_one_word_excluded": 1, "one_word_unknown": 0, "broken_count": 13, "limit_down_count": 45, "indices": []}

## 估算值
{"market": {"up": 2030, "down": 3355, "flat": 200, "turnover_yuan": 1141081989977.0, "records": 5585, "unknown_direction": 0, "unknown_amount": 0, "source": "新浪", "scope": "沪深北候选范围（以官方名单核验结果为准）", "note": "收盘后实时快照汇总；分页完整性和行情日期未获独立验证，可能含停牌平盘"}}

## 一进二
{"status": "observation_only", "denominator": 16, "promoted_count": 5, "broken_count": 1, "observation_rate": 0.3125, "verified_tradable_rate": null}

观察样本仅排除已知一字板，T字/短暂开板不保证成交。实际可交易晋级率与真实策略收益均缺失。

## 缺失数据
- 深圳A股成交额交叉核验未通过或不可比较
- 首板后续跟踪存在历史名单或价格缺失，详见followup
- 上证指数指定日期收盘值
- 深证成指指定日期收盘值
- 创业板指指定日期收盘值
- 中证2000指定日期收盘值

## 候选股价格覆盖
{"historical_available": 0, "historical_fetched": 0, "reused": 0, "missing_codes": [], "budget_seconds": 420, "note": "首板优先；历史价格为不复权日线，不能证明实际成交；实时快照仍为未独立核验估算"}

## 前两交易日首板后续跟踪
{"rows": 65, "prices_available": 16, "missing_archive_dates": [], "missing_price_codes": ["000026", "000700", "000985", "001326", "001339", "002012", "002126", "002164", "002212", "002232", "002235", "002292", "002347", "002439", "002472", "002474", "002645", "002681", "002702", "002708", "002724", "002870", "002872", "002889", "002903", "002979", "003033", "600058", "600152", "600293", "600376", "600868", "601777", "603009", "603028", "603106", "603232", "603270", "603284", "603337", "603348", "603580", "603626", "603662", "603906", "603915", "603926", "603976", "605288"], "budget_seconds": 300, "note": "按交易日追踪首板后第1/2个交易日，不推断成交或策略收益"}

## 市场交叉核验
{"trade_date": "2026-12-28", "status": "code_coverage_matched", "expected_count": 5585, "observed_count": 5585, "missing_codes": [], "unexpected_codes": [], "duplicate_codes": [], "unavailable_rosters": [], "exchanges": {"sh_main": {"expected": 1700, "observed": 1700, "missing_codes": []}, "sh_star": {"expected": 619, "observed": 619, "missing_codes": []}, "sz": {"expected": 2906, "observed": 2906, "missing_codes": []}, "bj": {"expected": 360, "observed": 360, "missing_codes": []}}, "all_market_verified": false, "note": "官方当前上市名单核对代码覆盖，不独立证明每只行情日期/收盘时点；停牌仍应保留且不能把缺失当平盘", "szse_turnover_check": {"status": "not_comparable", "date_basis": "官方接口请求日期；返回表无独立日期列", "tolerance": 0.005}, "initial_missing_codes": ["689009"], "daily_supplement_codes": ["689009"], "archived_roster_sources": {}}

主观题材三问及新鲜度均待人工证据与评分；总分限制0–15。收益字段待验证买入与第三交易日行情后补充。

## 接口状态
- calendar: ok，行数=8797
- limit_up: ok，行数=44
- yesterday_pool: ok，行数=24
- broken: ok，行数=16
- limit_down: ok，行数=46
- spot: error，行数=None
- spot_fallback: error，行数=None
- spot_fallback_retry: ok，行数=5584
- official_roster_sh_main: ok，行数=1700
- official_roster_sh_star: ok，行数=619
- official_roster_sz: error，行数=None
- official_roster_sz_retry1: ok，行数=2906
- official_roster_bj: ok，行数=360
- official_szse_summary: ok，行数=1
- market_quote_689009: ok，行数=1
- price_000026: empty_unverified，行数=0
- price_000628: ok，行数=1
- price_000700: empty_unverified，行数=0
- price_000837: ok，行数=1
- price_000985: empty_unverified，行数=0
- price_001326: empty_unverified，行数=0
- price_001339: empty_unverified，行数=0
- price_002012: empty_unverified，行数=0
- price_002126: empty_unverified，行数=0
- price_002164: empty_unverified，行数=0
- price_002172: ok，行数=1
- price_002212: empty_unverified，行数=0
- price_002232: empty_unverified，行数=0
- price_002235: empty_unverified，行数=0
- price_002292: empty_unverified，行数=0
- price_002347: empty_unverified，行数=0
- price_002439: empty_unverified，行数=0
- price_002472: empty_unverified，行数=0
- price_002474: empty_unverified，行数=0
- price_002645: empty_unverified，行数=0
- price_002681: empty_unverified，行数=0
- price_002702: empty_unverified，行数=0
- price_002708: empty_unverified，行数=0
- price_002724: empty_unverified，行数=0
- price_002870: empty_unverified，行数=0
- price_002872: empty_unverified，行数=0
- price_002882: ok，行数=1
- price_002889: empty_unverified，行数=0
- price_002903: empty_unverified，行数=0
- price_002979: empty_unverified，行数=0
- price_003033: empty_unverified，行数=0
- price_003040: ok，行数=1
- price_600058: empty_unverified，行数=0
- price_600114: ok，行数=1
- price_600120: ok，行数=1
- price_600152: empty_unverified，行数=0
- price_600293: empty_unverified，行数=0
- price_600376: empty_unverified，行数=0
- price_600392: ok，行数=1
- price_600571: ok，行数=1
- price_600579: ok，行数=1
- price_600721: ok，行数=1
- price_600868: empty_unverified，行数=0
- price_601777: empty_unverified，行数=0
- price_603009: empty_unverified，行数=0
- price_603028: empty_unverified，行数=0
- price_603106: empty_unverified，行数=0
- price_603112: ok，行数=1
- price_603113: ok，行数=1
- price_603135: ok，行数=1
- price_603138: ok，行数=1
- price_603232: empty_unverified，行数=0
- price_603270: empty_unverified，行数=0
- price_603284: empty_unverified，行数=0
- price_603337: empty_unverified，行数=0
- price_603348: empty_unverified，行数=0
- price_603580: empty_unverified，行数=0
- price_603626: empty_unverified，行数=0
- price_603662: empty_unverified，行数=0
- price_603755: ok，行数=1
- price_603906: empty_unverified，行数=0
- index_sh000001: error，行数=None
- index_retry_sh000001: error，行数=None
- index_fallback_sh000001: empty_unverified，行数=0
- index_sz399001: error，行数=None
- index_retry_sz399001: error，行数=None
- index_fallback_sz399001: empty_unverified，行数=0
- index_sz399006: error，行数=None
- index_retry_sz399006: error，行数=None
- index_fallback_sz399006: empty_unverified，行数=0
- index_csi932000: error，行数=None
- index_retry_csi932000: error，行数=None
- index_official_csi932000: error，行数=None
