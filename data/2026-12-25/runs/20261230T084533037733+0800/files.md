# 文件清单

| 路径 | 记录数 | 缺失字段（数量） |
|---|---:|---|
| clean/broken.csv | 13 | all_day_one_word:13, entry_price:13, height:13, last_seal:13, max_adverse_excursion:13, price_date:13, third_day_return:13 |
| clean/broken.json | 13 | all_day_one_word:13, entry_price:13, height:13, last_seal:13, max_adverse_excursion:13, price_date:13, third_day_return:13 |
| clean/candidate_prices.csv | 0 | 无 |
| clean/candidate_prices.json | 0 | 无 |
| clean/first_board_candidates.csv | 16 | entry_price:16, max_adverse_excursion:16, price_date:16, third_day_return:16 |
| clean/first_board_candidates.json | 16 | entry_price:16, max_adverse_excursion:16, price_date:16, third_day_return:16 |
| clean/first_board_followup.csv | 74 | entry_price:74, max_adverse_excursion:74, third_day_return:74 |
| clean/first_board_followup.json | 74 | entry_price:74, max_adverse_excursion:74, third_day_return:74 |
| clean/followup_prices.csv | 74 | origin_run:4, reused_from_prior_run:4 |
| clean/followup_prices.json | 74 | origin_run:4, reused_from_prior_run:4 |
| clean/indices.csv | 4 | amount:1, high:1, index_code:3, low:1, open:1, source:3, volume:3 |
| clean/indices.json | 4 | amount:1, high:1, index_code:3, low:1, open:1, source:3, volume:3 |
| clean/limit_down.csv | 66 | all_day_one_word:66, entry_price:66, first_seal:66, height:66, max_adverse_excursion:66, open_count:66, price_date:66, third_day_return:66 |
| clean/limit_down.json | 66 | all_day_one_word:66, entry_price:66, first_seal:66, height:66, max_adverse_excursion:66, open_count:66, price_date:66, third_day_return:66 |
| clean/limit_up.csv | 23 | entry_price:23, max_adverse_excursion:23, price_date:23, third_day_return:23 |
| clean/limit_up.json | 23 | entry_price:23, max_adverse_excursion:23, price_date:23, third_day_return:23 |
| clean/market_quotes.csv | 5585 | quote_date:5584, quote_timestamp:5584, supplement_source:5584, volume_unit:5584, 买入:1, 卖出:1, 成交量:1, 时间戳:1, 昨收:1, 涨跌额:1 |
| clean/market_quotes.json | 5585 | quote_date:5584, quote_timestamp:5584, supplement_source:5584, volume_unit:5584, 买入:1, 卖出:1, 成交量:1, 时间戳:1, 昨收:1, 涨跌额:1 |
| clean/market_reconciliation.json | 1 | 无 |
| clean/promotion.json | 1 | verified_tradable_rate:1 |
| clean/promotion_rows.csv | 49 | entry_price:49, max_adverse_excursion:49, third_day_return:49 |
| clean/promotion_rows.json | 49 | entry_price:49, max_adverse_excursion:49, third_day_return:49 |
| clean/yesterday_pool.csv | 57 | all_day_one_word:57, entry_price:57, first_seal:57, height:57, last_seal:57, max_adverse_excursion:57, open_count:57, price_date:57, third_day_return:57 |
| clean/yesterday_pool.json | 57 | all_day_one_word:57, entry_price:57, first_seal:57, height:57, last_seal:57, max_adverse_excursion:57, open_count:57, price_date:57, third_day_return:57 |
| raw/broken.csv | 15 | 无 |
| raw/broken.json | 15 | 无 |
| raw/calendar.csv | 9040 | 无 |
| raw/calendar.json | 9040 | 无 |
| raw/index_fallback_sz399001.csv | 1 | 无 |
| raw/index_fallback_sz399001.json | 1 | 无 |
| raw/index_fallback_sz399006.csv | 1 | 无 |
| raw/index_fallback_sz399006.json | 1 | 无 |
| raw/index_official_csi932000.csv | 1 | 无 |
| raw/index_official_csi932000.json | 1 | 无 |
| raw/index_sh000001.csv | 1 | 无 |
| raw/index_sh000001.json | 1 | 无 |
| raw/limit_down.csv | 66 | 无 |
| raw/limit_down.json | 66 | 无 |
| raw/limit_up.csv | 24 | 无 |
| raw/limit_up.json | 24 | 无 |
| raw/official_szse_summary_retry.csv | 14 | 总市值:3, 流通市值:3 |
| raw/official_szse_summary_retry.json | 14 | 总市值:3, 流通市值:3 |
| raw/price_603926.csv | 1 | 无 |
| raw/price_603926.json | 1 | 无 |
| raw/price_603976.csv | 1 | 无 |
| raw/price_603976.json | 1 | 无 |
| raw/price_605108.csv | 1 | 无 |
| raw/price_605108.json | 1 | 无 |
| raw/price_605288.csv | 1 | 无 |
| raw/price_605288.json | 1 | 无 |
| raw/yesterday_pool.csv | 62 | 无 |
| raw/yesterday_pool.json | 62 | 无 |
| report.md | — | 无 |
| sources.json | 1 | 无 |
| summary.json | 1 | 无 |

来源及原始接口参数见 files.json 的 source_refs 与 sources.json；原始失败不视为空行情。
entry_price、third_day_return、max_adverse_excursion等未验证成交字段有意保留为空。
