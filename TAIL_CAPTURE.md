# 14:45尾盘快照

新增session=tail，采集窗口为北京时间14:45:00至14:50:00前，目标在14:50前完成主板全量归档和公开校验。目标不是时效保证，排队、上游、网络和发布延迟必须用实际记录判断。

复用现有market_snapshot、名单缓存、逐股校验、私有不可变归档、snapshot_public、SHA256及查询。原有midday/close、自动模式和两项ChatGPT任务均保留，研究模型与交易执行不在改动范围。

独立执行任务为market-tail.yml，使用单独的main-board-tail-snapshot并发组，避免被等待15:00的收盘任务阻塞。新增GitHub定时14:40预热、14:45重试；ChatGPT尾盘任务可在14:45主动启动这一固定任务。GitHub cron仍可能延迟，独立任务也受执行器及额度影响。

私有目录snapshot-data/YYYY-MM-DD/tail/runs/RUN_ID；公开目录market/tail、market/archive/YYYY-MM-DD/tail/RUN_ID。保留真实quote_timestamp、fetched_at、finished_at、coverage_ratio和timing，缺失不补零。旧午盘或收盘记录不转标为尾盘。

start_capture、market_status、query_market添加tail枚举，保持旧枚举兼容。market_status省略session时增加tail状态。start_capture尾盘仅在工作日14:45至14:50前启动，错过窗口不以收盘替代。查询同时检查清单、快照身份、SHA256、主板范围、条数及尾盘逐股时间窗口。

每次云端执行保存tail-delivery-measurement-RUN_ID产物，包含collection_seconds、public_files_verified_at、collection_to_public_verification_seconds、publication_deadline_met。GPT首次查询及分析完成时间不在这些指标中，不得把文件可下载等同于报告已送达。

2026-12-06为周日：开发和云端测试可验证软件行为，真实14:45行情性能需要下一交易日14:45实测。validation_only=true只运行云端测试，不采集行情、不写历史数据。
