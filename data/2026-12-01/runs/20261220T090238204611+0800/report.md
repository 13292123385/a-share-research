# 2026-12-01 A股收盘复盘

状态：complete_with_limitations；抓取时间：2026-12-20T09:02:38.204611+08:00

采集范围：closing_snapshot；采集状态：complete；研究状态：limited

## 已验证数据（仅指公开接口指定日期返回值，不代表审计或可成交）
{"mainboard_limit_up_count": 60, "mainboard_height": 5.0, "first_board_candidates": 40, "all_day_one_word_excluded": 7, "one_word_unknown": 0, "broken_count": 29, "limit_down_count": 16, "indices": [{"name": "上证指数", "symbol": "sh000001", "date": "2026-12-01T00:00:00.000", "open": 3644.2, "close": 3653.22, "high": 3667.18, "low": 3640.41, "amount": 546740435.0}, {"name": "深证成指", "symbol": "sz399001", "date": "2026-12-01T00:00:00.000", "open": 11034.14, "close": 11001.46, "high": 11137.79, "low": 10949.83, "amount": 658795161.0}, {"name": "创业板指", "symbol": "sz399006", "date": "2026-12-01T00:00:00.000", "open": 2494.69, "close": 2469.09, "high": 2528.0, "low": 2459.68, "amount": 204459989.0}, {"name": "中证2000", "symbol": "csi932000", "date": "2026-12-01T00:00:00.000", "close": 2606.13, "source": "中证指数官网", "index_code": "932000"}]}

## 估算值
{"market": {"up": 1533, "down": 3904, "flat": 144, "turnover_yuan": 1917480889587.0, "records": 5581, "unknown_direction": 0, "unknown_amount": 0, "source": "新浪", "scope": "沪深北候选范围（以官方名单核验结果为准）", "note": "收盘后实时快照汇总；分页完整性和行情日期未获独立验证，可能含停牌平盘"}}

## 一进二
{"status": "observation_only", "denominator": 58, "promoted_count": 4, "broken_count": 2, "observation_rate": 0.06896551724137931, "verified_tradable_rate": null}

观察样本仅排除已知一字板，T字/短暂开板不保证成交。实际可交易晋级率与真实策略收益均缺失。

## 缺失数据
- 首板后续跟踪存在历史名单或价格缺失，详见followup

## 候选股价格覆盖
{"historical_available": 0, "historical_fetched": 0, "reused": 0, "missing_codes": [], "budget_seconds": 420, "note": "首板优先；历史价格为不复权日线，不能证明实际成交；实时快照仍为未独立核验估算"}

## 前两交易日首板后续跟踪
{"rows": 345, "prices_available": 269, "missing_archive_dates": [], "missing_price_codes": ["603306", "603316", "603319", "603322", "603337", "603358", "603375", "603380", "603400", "603407", "603421", "603435", "603459", "603496", "603500", "603516", "603608", "603626", "603629", "603636", "603650", "603655", "603661", "603663", "603667", "603679", "603680", "603683", "603686", "603688", "603690", "603722", "603728", "603738", "603739", "603757", "603773", "603800", "603809", "603859", "603880", "603893", "603895", "603901", "603912", "603917", "603918", "603927", "603929", "603931", "603936", "603938", "603950", "603955", "603956", "603978", "603986", "603990", "603997", "605018", "605111", "605118", "605133", "605168", "605178", "605208", "605255", "605287", "605288", "605289", "605318", "605358", "605376", "605389", "605398", "605588"], "budget_seconds": 300, "note": "按交易日追踪首板后第1/2个交易日，不推断成交或策略收益"}

## 市场交叉核验
{"trade_date": "2026-12-01", "status": "code_coverage_matched", "expected_count": 5581, "observed_count": 5581, "missing_codes": [], "unexpected_codes": [], "duplicate_codes": [], "unavailable_rosters": [], "exchanges": {"sh_main": {"expected": 1700, "observed": 1700, "missing_codes": []}, "sh_star": {"expected": 619, "observed": 619, "missing_codes": []}, "sz": {"expected": 2905, "observed": 2905, "missing_codes": []}, "bj": {"expected": 357, "observed": 357, "missing_codes": []}}, "all_market_verified": false, "note": "官方当前上市名单核对代码覆盖，不独立证明每只行情日期/收盘时点；停牌仍应保留且不能把缺失当平盘", "szse_turnover_check": {"status": "within_tolerance", "date_basis": "官方接口请求日期；返回表无独立日期列", "tolerance": 0.005, "official_yuan": 1013882950558.3201, "snapshot_yuan": 1012208893308.0, "relative_difference": 0.0016511346298882005}, "initial_missing_codes": [], "daily_supplement_codes": [], "archived_roster_sources": {"sh_main": "20261201T212457359051+0800/raw/official_roster_sh_main.json", "sh_star": "20261201T212457359051+0800/raw/official_roster_sh_star.json", "sz": "20261201T212457359051+0800/raw/official_roster_sz_retry1.json", "bj": "20261201T212457359051+0800/raw/official_roster_bj.json"}}

主观题材三问及新鲜度均待人工证据与评分；总分限制0–15。收益字段待验证买入与第三交易日行情后补充。

## 接口状态
- calendar: ok，行数=8797
- limit_up: ok，行数=65
- yesterday_pool: ok，行数=224
- broken: ok，行数=38
- limit_down: ok，行数=16
- official_szse_summary: error，行数=None
- official_szse_summary_retry: ok，行数=14
- price_600571: ok，行数=1
- price_600584: ok，行数=1
- price_600589: ok，行数=1
- price_600602: ok，行数=1
- price_600619: ok，行数=1
- price_600641: ok，行数=1
- price_600651: ok，行数=1
- price_600666: ok，行数=1
- price_600667: ok，行数=1
- price_600683: ok，行数=1
- price_600699: ok，行数=1
- price_600715: ok，行数=1
- price_600797: ok，行数=1
- price_600825: ok，行数=1
- price_600839: ok，行数=1
- price_600850: ok，行数=1
- price_600895: ok，行数=1
- price_601133: ok，行数=1
- price_601208: ok，行数=1
- price_601519: ok，行数=1
- price_601595: ok，行数=1
- price_601789: ok，行数=1
- price_601869: ok，行数=1
- price_601908: ok，行数=1
- price_603002: ok，行数=1
- price_603005: ok，行数=1
- price_603007: ok，行数=1
- price_603009: ok，行数=1
- price_603015: ok，行数=1
- price_603019: ok，行数=1
- price_603031: ok，行数=1
- price_603033: ok，行数=1
- price_603037: ok，行数=1
- price_603038: ok，行数=1
- price_603040: ok，行数=1
- price_603045: ok，行数=1
- price_603052: ok，行数=1
- price_603061: ok，行数=1
- price_603063: ok，行数=1
- price_603067: ok，行数=1
- price_603068: ok，行数=1
- price_603078: ok，行数=1
- price_603080: ok，行数=1
- price_603083: ok，行数=1
- price_603090: ok，行数=1
- price_603105: ok，行数=1
- price_603119: ok，行数=1
- price_603124: ok，行数=1
- price_603127: ok，行数=1
- price_603138: ok，行数=1
- price_603163: ok，行数=1
- price_603171: ok，行数=1
- price_603172: ok，行数=1
- price_603175: ok，行数=1
- price_603179: ok，行数=1
- price_603186: ok，行数=1
- price_603213: ok，行数=1
- price_603220: ok，行数=1
- price_603226: ok，行数=1
- price_603228: ok，行数=1
- price_603232: ok，行数=1
- price_603236: ok，行数=1
- price_603256: ok，行数=1
- price_603283: ok，行数=1
- price_603285: ok，行数=1
- price_603286: ok，行数=1
- price_603296: ok，行数=1
- price_603297: ok，行数=1
- price_603303: ok，行数=1
- price_603305: ok，行数=1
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
