# 文件清单

| 路径 | 记录数 | 缺失字段（数量） |
|---|---:|---|
| clean/broken.csv | 14 | all_day_one_word:14, entry_price:14, height:14, last_seal:14, max_adverse_excursion:14, price_date:14, third_day_return:14 |
| clean/broken.json | 14 | all_day_one_word:14, entry_price:14, height:14, last_seal:14, max_adverse_excursion:14, price_date:14, third_day_return:14 |
| clean/candidate_prices.csv | 0 | 无 |
| clean/candidate_prices.json | 0 | 无 |
| clean/first_board_candidates.csv | 54 | entry_price:54, max_adverse_excursion:54, price_date:54, third_day_return:54 |
| clean/first_board_candidates.json | 54 | entry_price:54, max_adverse_excursion:54, price_date:54, third_day_return:54 |
| clean/first_board_followup.csv | 76 | entry_price:76, max_adverse_excursion:76, third_day_return:76 |
| clean/first_board_followup.json | 76 | entry_price:76, max_adverse_excursion:76, third_day_return:76 |
| clean/followup_prices.csv | 76 | 无 |
| clean/followup_prices.json | 76 | 无 |
| clean/indices.csv | 4 | amount:1, high:1, index_code:3, low:1, open:1, source:3, volume:2 |
| clean/indices.json | 4 | amount:1, high:1, index_code:3, low:1, open:1, source:3, volume:2 |
| clean/limit_down.csv | 16 | all_day_one_word:16, entry_price:16, first_seal:16, height:16, max_adverse_excursion:16, open_count:16, price_date:16, third_day_return:16 |
| clean/limit_down.json | 16 | all_day_one_word:16, entry_price:16, first_seal:16, height:16, max_adverse_excursion:16, open_count:16, price_date:16, third_day_return:16 |
| clean/limit_up.csv | 61 | entry_price:61, max_adverse_excursion:61, price_date:61, third_day_return:61 |
| clean/limit_up.json | 61 | entry_price:61, max_adverse_excursion:61, price_date:61, third_day_return:61 |
| clean/market_quotes.csv | 5587 | quote_date:5586, quote_timestamp:5586, supplement_source:5586, volume_unit:5586, 买入:1, 卖出:1, 成交量:1, 时间戳:1, 昨收:1, 涨跌额:1 |
| clean/market_quotes.json | 5587 | quote_date:5586, quote_timestamp:5586, supplement_source:5586, volume_unit:5586, 买入:1, 卖出:1, 成交量:1, 时间戳:1, 昨收:1, 涨跌额:1 |
| clean/market_reconciliation.json | 1 | 无 |
| clean/promotion.json | 1 | verified_tradable_rate:1 |
| clean/promotion_rows.csv | 31 | entry_price:31, max_adverse_excursion:31, third_day_return:31 |
| clean/promotion_rows.json | 31 | entry_price:31, max_adverse_excursion:31, third_day_return:31 |
| clean/yesterday_pool.csv | 38 | all_day_one_word:38, entry_price:38, first_seal:38, height:38, last_seal:38, max_adverse_excursion:38, open_count:38, price_date:38, third_day_return:38 |
| clean/yesterday_pool.json | 38 | all_day_one_word:38, entry_price:38, first_seal:38, height:38, last_seal:38, max_adverse_excursion:38, open_count:38, price_date:38, third_day_return:38 |
| raw/broken.csv | 18 | 无 |
| raw/broken.json | 18 | 无 |
| raw/calendar.csv | 9040 | 无 |
| raw/calendar.json | 9040 | 无 |
| raw/index_fallback_sz399006.csv | 1 | 无 |
| raw/index_fallback_sz399006.json | 1 | 无 |
| raw/index_official_csi932000.csv | 1 | 无 |
| raw/index_official_csi932000.json | 1 | 无 |
| raw/index_retry_sz399001.csv | 1 | 无 |
| raw/index_retry_sz399001.json | 1 | 无 |
| raw/index_sh000001.csv | 1 | 无 |
| raw/index_sh000001.json | 1 | 无 |
| raw/limit_down.csv | 16 | 无 |
| raw/limit_down.json | 16 | 无 |
| raw/limit_up.csv | 77 | 无 |
| raw/limit_up.json | 77 | 无 |
| raw/market_quote_689009.csv | 1 | 成交量:1 |
| raw/market_quote_689009.json | 1 | 成交量:1 |
| raw/official_szse_summary_retry.csv | 14 | 总市值:3, 流通市值:3 |
| raw/official_szse_summary_retry.json | 14 | 总市值:3, 流通市值:3 |
| raw/spot_fallback.csv | 5586 | 无 |
| raw/spot_fallback.json | 5586 | 无 |
| raw/yesterday_pool.csv | 41 | 无 |
| raw/yesterday_pool.json | 41 | 无 |
| report.md | — | 无 |
| sources.json | 1 | 无 |
| summary.json | 1 | 无 |

来源及原始接口参数见 files.json 的 source_refs 与 sources.json；原始失败不视为空行情。
entry_price、third_day_return、max_adverse_excursion等未验证成交字段有意保留为空。
