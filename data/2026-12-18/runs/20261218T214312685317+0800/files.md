# 文件清单

| 路径 | 记录数 | 缺失字段（数量） |
|---|---:|---|
| clean/broken.csv | 14 | all_day_one_word:14, entry_price:14, height:14, last_seal:14, max_adverse_excursion:14, price_date:14, third_day_return:14 |
| clean/broken.json | 14 | all_day_one_word:14, entry_price:14, height:14, last_seal:14, max_adverse_excursion:14, price_date:14, third_day_return:14 |
| clean/candidate_prices.csv | 0 | 无 |
| clean/candidate_prices.json | 0 | 无 |
| clean/first_board_candidates.csv | 36 | entry_price:36, max_adverse_excursion:36, price_date:36, third_day_return:36 |
| clean/first_board_candidates.json | 36 | entry_price:36, max_adverse_excursion:36, price_date:36, third_day_return:36 |
| clean/first_board_followup.csv | 60 | entry_price:60, max_adverse_excursion:60, third_day_return:60 |
| clean/first_board_followup.json | 60 | entry_price:60, max_adverse_excursion:60, third_day_return:60 |
| clean/followup_prices.csv | 60 | 无 |
| clean/followup_prices.json | 60 | 无 |
| clean/indices.csv | 4 | amount:1, high:1, index_code:3, low:1, open:1, source:3 |
| clean/indices.json | 4 | amount:1, high:1, index_code:3, low:1, open:1, source:3 |
| clean/limit_down.csv | 11 | all_day_one_word:11, entry_price:11, first_seal:11, height:11, max_adverse_excursion:11, open_count:11, price_date:11, third_day_return:11 |
| clean/limit_down.json | 11 | all_day_one_word:11, entry_price:11, first_seal:11, height:11, max_adverse_excursion:11, open_count:11, price_date:11, third_day_return:11 |
| clean/limit_up.csv | 46 | entry_price:46, max_adverse_excursion:46, price_date:46, third_day_return:46 |
| clean/limit_up.json | 46 | entry_price:46, max_adverse_excursion:46, price_date:46, third_day_return:46 |
| clean/market_quotes.csv | 5583 | quote_date:5582, quote_timestamp:5582, supplement_source:5582, volume_unit:5582, 买入:1, 卖出:1, 成交量:1, 时间戳:1, 昨收:1, 涨跌额:1 |
| clean/market_quotes.json | 5583 | quote_date:5582, quote_timestamp:5582, supplement_source:5582, volume_unit:5582, 买入:1, 卖出:1, 成交量:1, 时间戳:1, 昨收:1, 涨跌额:1 |
| clean/market_reconciliation.json | 1 | 无 |
| clean/promotion.json | 1 | verified_tradable_rate:1 |
| clean/promotion_rows.csv | 36 | entry_price:36, max_adverse_excursion:36, third_day_return:36 |
| clean/promotion_rows.json | 36 | entry_price:36, max_adverse_excursion:36, third_day_return:36 |
| clean/yesterday_pool.csv | 43 | all_day_one_word:43, entry_price:43, first_seal:43, height:43, last_seal:43, max_adverse_excursion:43, open_count:43, price_date:43, third_day_return:43 |
| clean/yesterday_pool.json | 43 | all_day_one_word:43, entry_price:43, first_seal:43, height:43, last_seal:43, max_adverse_excursion:43, open_count:43, price_date:43, third_day_return:43 |
| raw/broken.csv | 17 | 无 |
| raw/broken.json | 17 | 无 |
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
| raw/limit_down.csv | 12 | 无 |
| raw/limit_down.json | 12 | 无 |
| raw/limit_up.csv | 50 | 无 |
| raw/limit_up.json | 50 | 无 |
| raw/official_szse_summary_retry.csv | 14 | 总市值:3, 流通市值:3 |
| raw/official_szse_summary_retry.json | 14 | 总市值:3, 流通市值:3 |
| raw/yesterday_pool.csv | 48 | 无 |
| raw/yesterday_pool.json | 48 | 无 |
| report.md | — | 无 |
| sources.json | 1 | 无 |
| summary.json | 1 | 无 |

来源及原始接口参数见 files.json 的 source_refs 与 sources.json；原始失败不视为空行情。
entry_price、third_day_return、max_adverse_excursion等未验证成交字段有意保留为空。
