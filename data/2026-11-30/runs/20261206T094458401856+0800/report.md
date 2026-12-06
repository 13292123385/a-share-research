# 2026-11-30 A股收盘复盘

状态：partial；抓取时间：2026-12-06T09:44:58.401856+08:00

采集范围：closing_snapshot；采集状态：partial；研究状态：limited

## 已验证数据（仅指公开接口指定日期返回值，不代表审计或可成交）
{"mainboard_limit_up_count": 187, "mainboard_height": 5.0, "first_board_candidates": 59, "all_day_one_word_excluded": 15, "one_word_unknown": 0, "broken_count": 28, "limit_down_count": null, "indices": [{"name": "上证指数", "symbol": "sh000001", "date": "2026-11-30T00:00:00.000", "open": 3600.54, "close": 3674.49, "high": 3674.49, "low": 3592.51, "amount": 643970960.0}, {"name": "深证成指", "symbol": "sz399001", "date": "2026-11-30T00:00:00.000", "open": 10853.29, "close": 11153.74, "high": 11178.3, "low": 10708.01, "amount": 768758791.0}, {"name": "创业板指", "symbol": "sz399006", "date": "2026-11-30T00:00:00.000", "open": 2442.59, "close": 2542.18, "high": 2556.16, "low": 2392.07, "amount": 251285653.0}, {"name": "中证2000", "symbol": "csi932000", "date": "2026-11-30T00:00:00.000", "close": 2645.09, "source": "中证指数官网", "index_code": "932000"}]}

## 估算值
{"market": {"up": 4958, "down": 525, "flat": 98, "turnover_yuan": 2347071395698.0, "records": 5581, "unknown_direction": 0, "unknown_amount": 0, "source": "新浪", "scope": "沪深北候选范围（以官方名单核验结果为准）", "note": "收盘后实时快照汇总；分页完整性和行情日期未获独立验证，可能含停牌平盘"}}

## 一进二
{"status": "observation_only", "denominator": 279, "promoted_count": 108, "broken_count": 9, "observation_rate": 0.3870967741935484, "verified_tradable_rate": null}

观察样本仅排除已知一字板，T字/短暂开板不保证成交。实际可交易晋级率与真实策略收益均缺失。

## 缺失数据
- 首板后续跟踪存在历史名单或价格缺失，详见followup
- limit_down:empty_unverified

## 候选股价格覆盖
{"historical_available": 0, "historical_fetched": 0, "reused": 0, "missing_codes": [], "budget_seconds": 420, "note": "首板优先；历史价格为不复权日线，不能证明实际成交；实时快照仍为未独立核验估算"}

## 前两交易日首板后续跟踪
{"rows": 334, "prices_available": 140, "missing_archive_dates": [], "missing_price_codes": ["002929", "002930", "002938", "002943", "002947", "002949", "002957", "002963", "002971", "002972", "002975", "002979", "002980", "002988", "002990", "003005", "003007", "003018", "003019", "003021", "003026", "003031", "003033", "003036", "003040", "003043", "600071", "600095", "600105", "600114", "600127", "600162", "600176", "600183", "600185", "600186", "600206", "600246", "600330", "600345", "600353", "600378", "600410", "600446", "600460", "600487", "600498", "600499", "600520", "600536", "600552", "600567", "600571", "600584", "600589", "600602", "600619", "600628", "600629", "600641", "600651", "600666", "600667", "600683", "600691", "600797", "600825", "600839", "600850", "600895", "600963", "601133", "601208", "601519", "601789", "601869", "603002", "603005", "603009", "603015", "603019", "603031", "603033", "603037", "603038", "603040", "603045", "603051", "603052", "603061", "603063", "603067", "603068", "603078", "603080", "603083", "603090", "603109", "603118", "603119", "603124", "603127", "603138", "603163", "603166", "603171", "603172", "603175", "603186", "603203", "603213", "603220", "603228", "603236", "603256", "603278", "603283", "603285", "603296", "603297", "603303", "603305", "603306", "603316", "603319", "603322", "603337", "603358", "603373", "603375", "603380", "603386", "603396", "603400", "603407", "603421", "603459", "603496", "603586", "603608", "603626", "603629", "603636", "603650", "603655", "603661", "603663", "603667", "603679", "603680", "603683", "603687", "603688", "603690", "603703", "603722", "603738", "603739", "603757", "603773", "603800", "603859", "603893", "603895", "603901", "603912", "603917", "603918", "603927", "603929", "603931", "603936", "603938", "603950", "603955", "603956", "603978", "603986", "603990", "603997", "605058", "605111", "605118", "605168", "605178", "605208", "605255", "605289", "605318", "605358", "605376", "605389", "605398", "605588"], "budget_seconds": 300, "note": "按交易日追踪首板后第1/2个交易日，不推断成交或策略收益"}

## 市场交叉核验
{"trade_date": "2026-11-30", "status": "code_coverage_matched", "expected_count": 5581, "observed_count": 5581, "missing_codes": [], "unexpected_codes": [], "duplicate_codes": [], "unavailable_rosters": [], "exchanges": {"sh_main": {"expected": 1700, "observed": 1700, "missing_codes": []}, "sh_star": {"expected": 619, "observed": 619, "missing_codes": []}, "sz": {"expected": 2905, "observed": 2905, "missing_codes": []}, "bj": {"expected": 357, "observed": 357, "missing_codes": []}}, "all_market_verified": false, "note": "官方当前上市名单核对代码覆盖，不独立证明每只行情日期/收盘时点；停牌仍应保留且不能把缺失当平盘", "szse_turnover_check": {"status": "within_tolerance", "date_basis": "官方接口请求日期；返回表无独立日期列", "tolerance": 0.005, "official_yuan": 1230719617692.4, "snapshot_yuan": 1228858333435.0, "relative_difference": 0.0015123544230893236}, "initial_missing_codes": [], "daily_supplement_codes": [], "archived_roster_sources": {"sh_main": "20261130T194252290958+0800/raw/official_roster_sh_main.json", "sh_star": "20261130T194252290958+0800/raw/official_roster_sh_star.json", "sz": "20261130T194252290958+0800/raw/official_roster_sz_retry1.json", "bj": "20261130T194252290958+0800/raw/official_roster_bj.json"}}

主观题材三问及新鲜度均待人工证据与评分；总分限制0–15。收益字段待验证买入与第三交易日行情后补充。

## 接口状态
- calendar: ok，行数=8797
- limit_up: ok，行数=226
- yesterday_pool: ok，行数=417
- broken: ok，行数=34
- limit_down: empty_unverified，行数=0
- official_szse_summary: error，行数=None
- official_szse_summary_retry: ok，行数=14
- price_002261: ok，行数=1
- price_002272: ok，行数=1
- price_002281: ok，行数=1
- price_002290: ok，行数=1
- price_002298: ok，行数=1
- price_002331: ok，行数=1
- price_002335: ok，行数=1
- price_002338: ok，行数=1
- price_002344: ok，行数=1
- price_002353: ok，行数=1
- price_002364: ok，行数=1
- price_002368: ok，行数=1
- price_002371: ok，行数=1
- price_002384: ok，行数=1
- price_002396: ok，行数=1
- price_002403: ok，行数=1
- price_002406: ok，行数=1
- price_002409: ok，行数=1
- price_002428: ok，行数=1
- price_002436: ok，行数=1
- price_002453: ok，行数=1
- price_002463: ok，行数=1
- price_002470: ok，行数=1
- price_002480: ok，行数=1
- price_002484: ok，行数=1
- price_002491: ok，行数=1
- price_002492: ok，行数=1
- price_002527: ok，行数=1
- price_002536: ok，行数=1
- price_002552: ok，行数=1
- price_002565: ok，行数=1
- price_002575: ok，行数=1
- price_002631: ok，行数=1
- price_002636: ok，行数=1
- price_002639: ok，行数=1
- price_002642: ok，行数=1
- price_002647: ok，行数=1
- price_002649: ok，行数=1
- price_002655: ok，行数=1
- price_002657: ok，行数=1
- price_002670: ok，行数=1
- price_002674: ok，行数=1
- price_002687: ok，行数=1
- price_002708: ok，行数=1
- price_002713: ok，行数=1
- price_002723: ok，行数=1
- price_002730: ok，行数=1
- price_002757: ok，行数=1
- price_002768: ok，行数=1
- price_002779: ok，行数=1
- price_002785: ok，行数=1
- price_002787: ok，行数=1
- price_002815: ok，行数=1
- price_002819: ok，行数=1
- price_002825: ok，行数=1
- price_002837: ok，行数=1
- price_002843: ok，行数=1
- price_002850: ok，行数=1
- price_002851: ok，行数=1
- price_002855: ok，行数=1
- price_002859: ok，行数=1
- price_002870: ok，行数=1
- price_002871: ok，行数=1
- price_002885: ok，行数=1
- price_002889: ok，行数=1
- price_002897: ok，行数=1
- price_002903: ok，行数=1
- price_002913: ok，行数=1
- price_002916: ok，行数=1
- price_002921: ok，行数=1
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
