# 文件清单

| 路径 | 记录数 | 缺失字段（数量） |
|---|---:|---|
| clean/broken.csv | 27 | all_day_one_word:27, entry_price:27, height:27, last_seal:27, max_adverse_excursion:27, price_date:27, third_day_return:27 |
| clean/broken.json | 27 | all_day_one_word:27, entry_price:27, height:27, last_seal:27, max_adverse_excursion:27, price_date:27, third_day_return:27 |
| clean/candidate_prices.csv | 0 | 无 |
| clean/candidate_prices.json | 0 | 无 |
| clean/first_board_candidates.csv | 31 | entry_price:31, max_adverse_excursion:31, price_date:31, third_day_return:31 |
| clean/first_board_candidates.json | 31 | entry_price:31, max_adverse_excursion:31, price_date:31, third_day_return:31 |
| clean/first_board_followup.csv | 70 | entry_price:70, max_adverse_excursion:70, third_day_return:70 |
| clean/first_board_followup.json | 70 | entry_price:70, max_adverse_excursion:70, third_day_return:70 |
| clean/followup_prices.csv | 70 | origin_run:4, reused_from_prior_run:4 |
| clean/followup_prices.json | 70 | origin_run:4, reused_from_prior_run:4 |
| clean/indices.csv | 4 | amount:1, high:1, index_code:3, low:1, open:1, source:3 |
| clean/indices.json | 4 | amount:1, high:1, index_code:3, low:1, open:1, source:3 |
| clean/limit_down.csv | 31 | all_day_one_word:31, entry_price:31, first_seal:31, height:31, max_adverse_excursion:31, open_count:31, price_date:31, third_day_return:31 |
| clean/limit_down.json | 31 | all_day_one_word:31, entry_price:31, first_seal:31, height:31, max_adverse_excursion:31, open_count:31, price_date:31, third_day_return:31 |
| clean/limit_up.csv | 37 | entry_price:37, max_adverse_excursion:37, price_date:37, third_day_return:37 |
| clean/limit_up.json | 37 | entry_price:37, max_adverse_excursion:37, price_date:37, third_day_return:37 |
| clean/market_quotes.csv | 5582 | quote_date:5581, quote_timestamp:5581, supplement_source:5581, volume_unit:5581, 买入:1, 卖出:1, 成交量:1, 时间戳:1, 昨收:1, 涨跌额:1 |
| clean/market_quotes.json | 5582 | quote_date:5581, quote_timestamp:5581, supplement_source:5581, volume_unit:5581, 买入:1, 卖出:1, 成交量:1, 时间戳:1, 昨收:1, 涨跌额:1 |
| clean/market_reconciliation.json | 1 | 无 |
| clean/promotion.json | 1 | verified_tradable_rate:1 |
| clean/promotion_rows.csv | 32 | entry_price:32, max_adverse_excursion:32, third_day_return:32 |
| clean/promotion_rows.json | 32 | entry_price:32, max_adverse_excursion:32, third_day_return:32 |
| clean/yesterday_pool.csv | 46 | all_day_one_word:46, entry_price:46, first_seal:46, height:46, last_seal:46, max_adverse_excursion:46, open_count:46, price_date:46, third_day_return:46 |
| clean/yesterday_pool.json | 46 | all_day_one_word:46, entry_price:46, first_seal:46, height:46, last_seal:46, max_adverse_excursion:46, open_count:46, price_date:46, third_day_return:46 |
| raw/broken.csv | 28 | 无 |
| raw/broken.json | 28 | 无 |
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
| raw/limit_down.csv | 31 | 无 |
| raw/limit_down.json | 31 | 无 |
| raw/limit_up.csv | 40 | 无 |
| raw/limit_up.json | 40 | 无 |
| raw/market_quote_689009.csv | 1 | 成交量:1 |
| raw/market_quote_689009.json | 1 | 成交量:1 |
| raw/official_roster_sh_main.csv | 1700 | 无 |
| raw/official_roster_sh_main.json | 1700 | 无 |
| raw/official_roster_sh_star.csv | 618 | 无 |
| raw/official_roster_sh_star.json | 618 | 无 |
| raw/official_szse_summary_retry.csv | 14 | 总市值:3, 流通市值:3 |
| raw/official_szse_summary_retry.json | 14 | 总市值:3, 流通市值:3 |
| raw/price_605068.csv | 1 | 无 |
| raw/price_605068.json | 1 | 无 |
| raw/price_605099.csv | 1 | 无 |
| raw/price_605099.json | 1 | 无 |
| raw/price_605258.csv | 1 | 无 |
| raw/price_605258.json | 1 | 无 |
| raw/price_605378.csv | 1 | 无 |
| raw/price_605378.json | 1 | 无 |
| raw/yesterday_pool.csv | 50 | 无 |
| raw/yesterday_pool.json | 50 | 无 |
| report.md | — | 无 |
| sources.json | 1 | 无 |
| summary.json | 1 | 无 |

来源及原始接口参数见 files.json 的 source_refs 与 sources.json；原始失败不视为空行情。
entry_price、third_day_return、max_adverse_excursion等未验证成交字段有意保留为空。
