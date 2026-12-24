# 文件清单

| 路径 | 记录数 | 缺失字段（数量） |
|---|---:|---|
| clean/broken.csv | 18 | all_day_one_word:18, entry_price:18, height:18, last_seal:18, max_adverse_excursion:18, price_date:18, third_day_return:18 |
| clean/broken.json | 18 | all_day_one_word:18, entry_price:18, height:18, last_seal:18, max_adverse_excursion:18, price_date:18, third_day_return:18 |
| clean/candidate_prices.csv | 0 | 无 |
| clean/candidate_prices.json | 0 | 无 |
| clean/first_board_candidates.csv | 49 | entry_price:49, max_adverse_excursion:49, price_date:49, third_day_return:49 |
| clean/first_board_candidates.json | 49 | entry_price:49, max_adverse_excursion:49, price_date:49, third_day_return:49 |
| clean/first_board_followup.csv | 44 | entry_price:44, max_adverse_excursion:44, third_day_return:44 |
| clean/first_board_followup.json | 44 | entry_price:44, max_adverse_excursion:44, third_day_return:44 |
| clean/followup_prices.csv | 44 | 无 |
| clean/followup_prices.json | 44 | 无 |
| clean/indices.csv | 4 | amount:1, high:1, index_code:3, low:1, open:1, source:3 |
| clean/indices.json | 4 | amount:1, high:1, index_code:3, low:1, open:1, source:3 |
| clean/limit_down.csv | 13 | all_day_one_word:13, entry_price:13, first_seal:13, height:13, max_adverse_excursion:13, open_count:13, price_date:13, third_day_return:13 |
| clean/limit_down.json | 13 | all_day_one_word:13, entry_price:13, first_seal:13, height:13, max_adverse_excursion:13, open_count:13, price_date:13, third_day_return:13 |
| clean/limit_up.csv | 57 | entry_price:57, max_adverse_excursion:57, price_date:57, third_day_return:57 |
| clean/limit_up.json | 57 | entry_price:57, max_adverse_excursion:57, price_date:57, third_day_return:57 |
| clean/market_quotes.csv | 5584 | quote_date:5583, quote_timestamp:5583, supplement_source:5583, volume_unit:5583, 买入:1, 卖出:1, 成交量:1, 时间戳:1, 昨收:1, 涨跌额:1 |
| clean/market_quotes.json | 5584 | quote_date:5583, quote_timestamp:5583, supplement_source:5583, volume_unit:5583, 买入:1, 卖出:1, 成交量:1, 时间戳:1, 昨收:1, 涨跌额:1 |
| clean/market_reconciliation.json | 1 | 无 |
| clean/promotion.json | 1 | verified_tradable_rate:1 |
| clean/promotion_rows.csv | 25 | entry_price:25, max_adverse_excursion:25, third_day_return:25 |
| clean/promotion_rows.json | 25 | entry_price:25, max_adverse_excursion:25, third_day_return:25 |
| clean/yesterday_pool.csv | 30 | all_day_one_word:30, entry_price:30, first_seal:30, height:30, last_seal:30, max_adverse_excursion:30, open_count:30, price_date:30, third_day_return:30 |
| clean/yesterday_pool.json | 30 | all_day_one_word:30, entry_price:30, first_seal:30, height:30, last_seal:30, max_adverse_excursion:30, open_count:30, price_date:30, third_day_return:30 |
| raw/broken.csv | 23 | 无 |
| raw/broken.json | 23 | 无 |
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
| raw/limit_down.csv | 14 | 无 |
| raw/limit_down.json | 14 | 无 |
| raw/limit_up.csv | 62 | 无 |
| raw/limit_up.json | 62 | 无 |
| raw/official_szse_summary_retry.csv | 14 | 总市值:3, 流通市值:3 |
| raw/official_szse_summary_retry.json | 14 | 总市值:3, 流通市值:3 |
| raw/yesterday_pool.csv | 32 | 无 |
| raw/yesterday_pool.json | 32 | 无 |
| report.md | — | 无 |
| sources.json | 1 | 无 |
| summary.json | 1 | 无 |

来源及原始接口参数见 files.json 的 source_refs 与 sources.json；原始失败不视为空行情。
entry_price、third_day_return、max_adverse_excursion等未验证成交字段有意保留为空。
