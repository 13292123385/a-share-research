# 文件清单

| 路径 | 记录数 | 缺失字段（数量） |
|---|---:|---|
| clean/broken.csv | 23 | all_day_one_word:23, entry_price:23, height:23, last_seal:23, max_adverse_excursion:23, price_date:23, third_day_return:23 |
| clean/broken.json | 23 | all_day_one_word:23, entry_price:23, height:23, last_seal:23, max_adverse_excursion:23, price_date:23, third_day_return:23 |
| clean/candidate_prices.csv | 0 | 无 |
| clean/candidate_prices.json | 0 | 无 |
| clean/first_board_candidates.csv | 36 | entry_price:36, max_adverse_excursion:36, price_date:36, third_day_return:36 |
| clean/first_board_candidates.json | 36 | entry_price:36, max_adverse_excursion:36, price_date:36, third_day_return:36 |
| clean/first_board_followup.csv | 55 | entry_price:55, max_adverse_excursion:55, third_day_return:55 |
| clean/first_board_followup.json | 55 | entry_price:55, max_adverse_excursion:55, third_day_return:55 |
| clean/followup_prices.csv | 55 | 无 |
| clean/followup_prices.json | 55 | 无 |
| clean/indices.csv | 4 | amount:1, high:1, index_code:3, low:1, open:1, source:3, volume:3 |
| clean/indices.json | 4 | amount:1, high:1, index_code:3, low:1, open:1, source:3, volume:3 |
| clean/limit_down.csv | 8 | all_day_one_word:8, entry_price:8, first_seal:8, height:8, max_adverse_excursion:8, open_count:8, price_date:8, third_day_return:8 |
| clean/limit_down.json | 8 | all_day_one_word:8, entry_price:8, first_seal:8, height:8, max_adverse_excursion:8, open_count:8, price_date:8, third_day_return:8 |
| clean/limit_up.csv | 43 | entry_price:43, max_adverse_excursion:43, price_date:43, third_day_return:43 |
| clean/limit_up.json | 43 | entry_price:43, max_adverse_excursion:43, price_date:43, third_day_return:43 |
| clean/market_quotes.csv | 5583 | quote_date:5581, quote_timestamp:5581, supplement_source:5581, volume_unit:5581, 买入:2, 卖出:2, 成交量:2, 时间戳:2, 昨收:2, 涨跌额:2 |
| clean/market_quotes.json | 5583 | quote_date:5581, quote_timestamp:5581, supplement_source:5581, volume_unit:5581, 买入:2, 卖出:2, 成交量:2, 时间戳:2, 昨收:2, 涨跌额:2 |
| clean/market_reconciliation.json | 1 | 无 |
| clean/promotion.json | 1 | verified_tradable_rate:1 |
| clean/promotion_rows.csv | 24 | entry_price:24, max_adverse_excursion:24, third_day_return:24 |
| clean/promotion_rows.json | 24 | entry_price:24, max_adverse_excursion:24, third_day_return:24 |
| clean/yesterday_pool.csv | 29 | all_day_one_word:29, entry_price:29, first_seal:29, height:29, last_seal:29, max_adverse_excursion:29, open_count:29, price_date:29, third_day_return:29 |
| clean/yesterday_pool.json | 29 | all_day_one_word:29, entry_price:29, first_seal:29, height:29, last_seal:29, max_adverse_excursion:29, open_count:29, price_date:29, third_day_return:29 |
| raw/broken.csv | 27 | 无 |
| raw/broken.json | 27 | 无 |
| raw/calendar.csv | 8797 | 无 |
| raw/calendar.json | 8797 | 无 |
| raw/index_fallback_sz399001.csv | 1 | 无 |
| raw/index_fallback_sz399001.json | 1 | 无 |
| raw/index_fallback_sz399006.csv | 1 | 无 |
| raw/index_fallback_sz399006.json | 1 | 无 |
| raw/index_official_csi932000.csv | 1 | 无 |
| raw/index_official_csi932000.json | 1 | 无 |
| raw/index_sh000001.csv | 1 | 无 |
| raw/index_sh000001.json | 1 | 无 |
| raw/limit_down.csv | 8 | 无 |
| raw/limit_down.json | 8 | 无 |
| raw/limit_up.csv | 48 | 无 |
| raw/limit_up.json | 48 | 无 |
| raw/official_szse_summary_retry.csv | 14 | 总市值:3, 流通市值:3 |
| raw/official_szse_summary_retry.json | 14 | 总市值:3, 流通市值:3 |
| raw/yesterday_pool.csv | 32 | 无 |
| raw/yesterday_pool.json | 32 | 无 |
| report.md | — | 无 |
| sources.json | 1 | 无 |
| summary.json | 1 | 无 |

来源及原始接口参数见 files.json 的 source_refs 与 sources.json；原始失败不视为空行情。
entry_price、third_day_return、max_adverse_excursion等未验证成交字段有意保留为空。
