# 文件清单

| 路径 | 记录数 | 缺失字段（数量） |
|---|---:|---|
| clean/broken.csv | 20 | all_day_one_word:20, entry_price:20, height:20, last_seal:20, max_adverse_excursion:20, price_date:20, third_day_return:20 |
| clean/broken.json | 20 | all_day_one_word:20, entry_price:20, height:20, last_seal:20, max_adverse_excursion:20, price_date:20, third_day_return:20 |
| clean/candidate_prices.csv | 0 | 无 |
| clean/candidate_prices.json | 0 | 无 |
| clean/first_board_candidates.csv | 34 | entry_price:34, max_adverse_excursion:34, price_date:34, third_day_return:34 |
| clean/first_board_candidates.json | 34 | entry_price:34, max_adverse_excursion:34, price_date:34, third_day_return:34 |
| clean/first_board_followup.csv | 122 | entry_price:122, max_adverse_excursion:122, third_day_return:122 |
| clean/first_board_followup.json | 122 | entry_price:122, max_adverse_excursion:122, third_day_return:122 |
| clean/followup_prices.csv | 122 | origin_run:2, reused_from_prior_run:2 |
| clean/followup_prices.json | 122 | origin_run:2, reused_from_prior_run:2 |
| clean/indices.csv | 4 | 无 |
| clean/indices.json | 4 | 无 |
| clean/limit_down.csv | 7 | all_day_one_word:7, entry_price:7, first_seal:7, height:7, max_adverse_excursion:7, open_count:7, price_date:7, third_day_return:7 |
| clean/limit_down.json | 7 | all_day_one_word:7, entry_price:7, first_seal:7, height:7, max_adverse_excursion:7, open_count:7, price_date:7, third_day_return:7 |
| clean/limit_up.csv | 49 | entry_price:49, max_adverse_excursion:49, price_date:49, third_day_return:49 |
| clean/limit_up.json | 49 | entry_price:49, max_adverse_excursion:49, price_date:49, third_day_return:49 |
| clean/market_quotes.csv | 5583 | quote_date:5582, quote_timestamp:5582, supplement_source:5582, volume_unit:5582, 买入:1, 卖出:1, 成交量:1, 时间戳:1, 昨收:1, 涨跌额:1 |
| clean/market_quotes.json | 5583 | quote_date:5582, quote_timestamp:5582, supplement_source:5582, volume_unit:5582, 买入:1, 卖出:1, 成交量:1, 时间戳:1, 昨收:1, 涨跌额:1 |
| clean/market_reconciliation.json | 1 | 无 |
| clean/promotion.json | 1 | verified_tradable_rate:1 |
| clean/promotion_rows.csv | 85 | entry_price:85, max_adverse_excursion:85, third_day_return:85 |
| clean/promotion_rows.json | 85 | entry_price:85, max_adverse_excursion:85, third_day_return:85 |
| clean/yesterday_pool.csv | 98 | all_day_one_word:98, entry_price:98, first_seal:98, height:98, last_seal:98, max_adverse_excursion:98, open_count:98, price_date:98, third_day_return:98 |
| clean/yesterday_pool.json | 98 | all_day_one_word:98, entry_price:98, first_seal:98, height:98, last_seal:98, max_adverse_excursion:98, open_count:98, price_date:98, third_day_return:98 |
| raw/broken.csv | 21 | 无 |
| raw/broken.json | 21 | 无 |
| raw/calendar.csv | 8797 | 无 |
| raw/calendar.json | 8797 | 无 |
| raw/index_csi932000.csv | 1 | 无 |
| raw/index_csi932000.json | 1 | 无 |
| raw/index_sh000001.csv | 1 | 无 |
| raw/index_sh000001.json | 1 | 无 |
| raw/index_sz399001.csv | 1 | 无 |
| raw/index_sz399001.json | 1 | 无 |
| raw/index_sz399006.csv | 1 | 无 |
| raw/index_sz399006.json | 1 | 无 |
| raw/limit_down.csv | 7 | 无 |
| raw/limit_down.json | 7 | 无 |
| raw/limit_up.csv | 53 | 无 |
| raw/limit_up.json | 53 | 无 |
| raw/official_szse_summary_retry.csv | 14 | 总市值:3, 流通市值:3 |
| raw/official_szse_summary_retry.json | 14 | 总市值:3, 流通市值:3 |
| raw/price_605338.csv | 1 | 无 |
| raw/price_605338.json | 1 | 无 |
| raw/price_605388.csv | 1 | 无 |
| raw/price_605388.json | 1 | 无 |
| raw/yesterday_pool.csv | 108 | 无 |
| raw/yesterday_pool.json | 108 | 无 |
| report.md | — | 无 |
| sources.json | 1 | 无 |
| summary.json | 1 | 无 |

来源及原始接口参数见 files.json 的 source_refs 与 sources.json；原始失败不视为空行情。
entry_price、third_day_return、max_adverse_excursion等未验证成交字段有意保留为空。
