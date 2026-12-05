# 文件清单

| 路径 | 记录数 | 缺失字段（数量） |
|---|---:|---|
| clean/broken.csv | 30 | all_day_one_word:30, amount:1, close:1, entry_price:30, height:30, high:1, last_seal:30, low:1, max_adverse_excursion:30, open:1, price_date:30, price_source:1, third_day_return:30, volume:1 |
| clean/broken.json | 30 | all_day_one_word:30, amount:1, close:1, entry_price:30, height:30, high:1, last_seal:30, low:1, max_adverse_excursion:30, open:1, price_date:30, price_source:1, third_day_return:30, volume:1 |
| clean/candidate_prices.csv | 0 | 无 |
| clean/candidate_prices.json | 0 | 无 |
| clean/first_board_candidates.csv | 33 | entry_price:33, max_adverse_excursion:33, price_date:33, third_day_return:33 |
| clean/first_board_candidates.json | 33 | entry_price:33, max_adverse_excursion:33, price_date:33, third_day_return:33 |
| clean/first_board_followup.csv | 123 | entry_price:123, max_adverse_excursion:123, third_day_return:123 |
| clean/first_board_followup.json | 123 | entry_price:123, max_adverse_excursion:123, third_day_return:123 |
| clean/followup_prices.csv | 123 | 无 |
| clean/followup_prices.json | 123 | 无 |
| clean/indices.csv | 4 | amount:1, high:1, index_code:3, low:1, open:1, source:3 |
| clean/indices.json | 4 | amount:1, high:1, index_code:3, low:1, open:1, source:3 |
| clean/limit_down.csv | 42 | all_day_one_word:42, amount:1, close:1, entry_price:42, first_seal:42, height:42, high:1, low:1, max_adverse_excursion:42, open:1, open_count:42, price_date:42, price_source:1, third_day_return:42, volume:1 |
| clean/limit_down.json | 42 | all_day_one_word:42, amount:1, close:1, entry_price:42, first_seal:42, height:42, high:1, low:1, max_adverse_excursion:42, open:1, open_count:42, price_date:42, price_source:1, third_day_return:42, volume:1 |
| clean/limit_up.csv | 46 | entry_price:46, max_adverse_excursion:46, price_date:46, third_day_return:46 |
| clean/limit_up.json | 46 | entry_price:46, max_adverse_excursion:46, price_date:46, third_day_return:46 |
| clean/market_quotes.csv | 5355 | quote_date:5350, quote_timestamp:5350, supplement_source:5350, volume_unit:5350, 买入:5, 卖出:5, 成交量:5, 时间戳:5, 昨收:5, 涨跌额:5 |
| clean/market_quotes.json | 5355 | quote_date:5350, quote_timestamp:5350, supplement_source:5350, volume_unit:5350, 买入:5, 卖出:5, 成交量:5, 时间戳:5, 昨收:5, 涨跌额:5 |
| clean/market_reconciliation.json | 1 | 无 |
| clean/promotion.json | 1 | verified_tradable_rate:1 |
| clean/promotion_rows.csv | 21 | entry_price:21, max_adverse_excursion:21, third_day_return:21 |
| clean/promotion_rows.json | 21 | entry_price:21, max_adverse_excursion:21, third_day_return:21 |
| clean/yesterday_pool.csv | 47 | all_day_one_word:47, entry_price:47, first_seal:47, height:47, last_seal:47, max_adverse_excursion:47, open_count:47, price_date:47, third_day_return:47 |
| clean/yesterday_pool.json | 47 | all_day_one_word:47, entry_price:47, first_seal:47, height:47, last_seal:47, max_adverse_excursion:47, open_count:47, price_date:47, third_day_return:47 |
| raw/broken.csv | 30 | 无 |
| raw/broken.json | 30 | 无 |
| raw/calendar.csv | 8797 | 无 |
| raw/calendar.json | 8797 | 无 |
| raw/index_fallback_sh000001.csv | 1 | 无 |
| raw/index_fallback_sh000001.json | 1 | 无 |
| raw/index_fallback_sz399001.csv | 1 | 无 |
| raw/index_fallback_sz399001.json | 1 | 无 |
| raw/index_fallback_sz399006.csv | 1 | 无 |
| raw/index_fallback_sz399006.json | 1 | 无 |
| raw/index_official_csi932000.csv | 1 | 无 |
| raw/index_official_csi932000.json | 1 | 无 |
| raw/limit_down.csv | 43 | 无 |
| raw/limit_down.json | 43 | 无 |
| raw/limit_up.csv | 51 | 无 |
| raw/limit_up.json | 51 | 无 |
| raw/official_szse_summary_retry.csv | 14 | 总市值:3, 流通市值:3 |
| raw/official_szse_summary_retry.json | 14 | 总市值:3, 流通市值:3 |
| raw/yesterday_pool.csv | 55 | 无 |
| raw/yesterday_pool.json | 55 | 无 |
| report.md | — | 无 |
| sources.json | 1 | 无 |
| summary.json | 1 | 无 |

来源及原始接口参数见 files.json 的 source_refs 与 sources.json；原始失败不视为空行情。
entry_price、third_day_return、max_adverse_excursion等未验证成交字段有意保留为空。
