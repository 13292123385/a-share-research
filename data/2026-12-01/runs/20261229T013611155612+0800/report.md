# 2026-12-01 A股收盘复盘

状态：partial；抓取时间：2026-12-29T01:36:11.155612+08:00

采集范围：closing_snapshot；采集状态：partial；研究状态：limited

## 已验证数据（仅指公开接口指定日期返回值，不代表审计或可成交）
{"broken_count": null, "limit_down_count": null, "indices": [{"name": "上证指数", "symbol": "sh000001", "date": "2026-12-01T00:00:00.000", "open": 3644.2, "close": 3653.22, "high": 3667.18, "low": 3640.41, "amount": 546740435.0}, {"name": "深证成指", "symbol": "sz399001", "date": "2026-12-01T00:00:00.000", "open": 11034.14, "close": 11001.46, "high": 11137.79, "low": 10949.83, "amount": 658795161.0}, {"name": "创业板指", "symbol": "sz399006", "date": "2026-12-01T00:00:00.000", "open": 2494.69, "close": 2469.09, "high": 2528.0, "low": 2459.68, "amount": 204459989.0}, {"name": "中证2000", "symbol": "csi932000", "date": "2026-12-01T00:00:00.000", "close": 2606.13, "source": "中证指数官网", "index_code": "932000"}]}

## 估算值
{"market": {"up": 1533, "down": 3904, "flat": 144, "turnover_yuan": 1917480889587.0, "records": 5581, "unknown_direction": 0, "unknown_amount": 0, "source": "新浪", "scope": "沪深北候选范围（以官方名单核验结果为准）", "note": "收盘后实时快照汇总；分页完整性和行情日期未获独立验证，可能含停牌平盘"}}

## 一进二
{"status": "missing_dependency", "observation_rate": null, "verified_tradable_rate": null}

观察样本仅排除已知一字板，T字/短暂开板不保证成交。实际可交易晋级率与真实策略收益均缺失。

## 缺失数据
- 首板后续跟踪存在历史名单或价格缺失，详见followup
- limit_up:empty_unverified
- yesterday_pool:empty_unverified
- broken:empty_unverified
- limit_down:empty_unverified

## 候选股价格覆盖
{"historical_available": 0, "historical_fetched": 0, "reused": 0, "missing_codes": [], "budget_seconds": 420, "note": "首板优先；历史价格为不复权日线，不能证明实际成交；实时快照仍为未独立核验估算"}

## 前两交易日首板后续跟踪
{"rows": 345, "prices_available": 335, "missing_archive_dates": [], "missing_price_codes": ["605255", "605287", "605288", "605289", "605318", "605358", "605376", "605389", "605398", "605588"], "budget_seconds": 300, "note": "按交易日追踪首板后第1/2个交易日，不推断成交或策略收益"}

## 市场交叉核验
{"trade_date": "2026-12-01", "status": "code_coverage_matched", "expected_count": 5581, "observed_count": 5581, "missing_codes": [], "unexpected_codes": [], "duplicate_codes": [], "unavailable_rosters": [], "exchanges": {"sh_main": {"expected": 1700, "observed": 1700, "missing_codes": []}, "sh_star": {"expected": 619, "observed": 619, "missing_codes": []}, "sz": {"expected": 2905, "observed": 2905, "missing_codes": []}, "bj": {"expected": 357, "observed": 357, "missing_codes": []}}, "all_market_verified": false, "note": "官方当前上市名单核对代码覆盖，不独立证明每只行情日期/收盘时点；停牌仍应保留且不能把缺失当平盘", "szse_turnover_check": {"status": "within_tolerance", "date_basis": "官方接口请求日期；返回表无独立日期列", "tolerance": 0.005, "official_yuan": 1013882950558.3201, "snapshot_yuan": 1012208893308.0, "relative_difference": 0.0016511346298882005}, "initial_missing_codes": [], "daily_supplement_codes": [], "archived_roster_sources": {"sh_main": "20261201T212457359051+0800/raw/official_roster_sh_main.json", "sh_star": "20261201T212457359051+0800/raw/official_roster_sh_star.json", "sz": "20261201T212457359051+0800/raw/official_roster_sz_retry1.json", "bj": "20261201T212457359051+0800/raw/official_roster_bj.json"}}

主观题材三问及新鲜度均待人工证据与评分；总分限制0–15。收益字段待验证买入与第三交易日行情后补充。

## 接口状态
- calendar: ok，行数=9040
- limit_up: empty_unverified，行数=0
- yesterday_pool: empty_unverified，行数=0
- broken: empty_unverified，行数=0
- limit_down: empty_unverified，行数=0
- official_szse_summary: error，行数=None
- official_szse_summary_retry: ok，行数=14
- price_603306: ok，行数=1
- price_603316: ok，行数=1
- price_603319: ok，行数=1
- price_603322: ok，行数=1
- price_603337: ok，行数=1
- price_603358: ok，行数=1
- price_603375: ok，行数=1
- price_603380: ok，行数=1
- price_603400: ok，行数=1
- price_603407: ok，行数=1
- price_603421: ok，行数=1
- price_603435: ok，行数=1
- price_603459: ok，行数=1
- price_603496: ok，行数=1
- price_603500: ok，行数=1
- price_603516: ok，行数=1
- price_603608: ok，行数=1
- price_603626: ok，行数=1
- price_603629: ok，行数=1
- price_603636: ok，行数=1
- price_603650: ok，行数=1
- price_603655: ok，行数=1
- price_603661: ok，行数=1
- price_603663: ok，行数=1
- price_603667: ok，行数=1
- price_603679: ok，行数=1
- price_603680: ok，行数=1
- price_603683: ok，行数=1
- price_603686: ok，行数=1
- price_603688: ok，行数=1
- price_603690: ok，行数=1
- price_603722: ok，行数=1
- price_603728: ok，行数=1
- price_603738: ok，行数=1
- price_603739: ok，行数=1
- price_603757: ok，行数=1
- price_603773: ok，行数=1
- price_603800: ok，行数=1
- price_603809: ok，行数=1
- price_603859: ok，行数=1
- price_603880: ok，行数=1
- price_603893: ok，行数=1
- price_603895: ok，行数=1
- price_603901: ok，行数=1
- price_603912: ok，行数=1
- price_603917: ok，行数=1
- price_603918: ok，行数=1
- price_603927: ok，行数=1
- price_603929: ok，行数=1
- price_603931: ok，行数=1
- price_603936: ok，行数=1
- price_603938: ok，行数=1
- price_603950: ok，行数=1
- price_603955: ok，行数=1
- price_603956: ok，行数=1
- price_603978: ok，行数=1
- price_603986: ok，行数=1
- price_603990: ok，行数=1
- price_603997: ok，行数=1
- price_605018: ok，行数=1
- price_605111: ok，行数=1
- price_605118: ok，行数=1
- price_605133: ok，行数=1
- price_605168: ok，行数=1
- price_605178: ok，行数=1
- price_605208: ok，行数=1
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
