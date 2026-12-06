"""Report measured tail delivery time without claiming GPT analysis is finished."""
import argparse
from datetime import datetime
import json
from pathlib import Path
from zoneinfo import ZoneInfo


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--run-path',required=True)
    parser.add_argument('--verified',required=True,choices=['true','false'])
    args=parser.parse_args()
    root=Path(args.run_path)
    snap=json.loads((root/'manifest.json').read_text(encoding='utf-8'))
    now=datetime.now(ZoneInfo('Asia/Shanghai'))
    start=datetime.fromisoformat(snap['fetched_at'])
    finish=datetime.fromisoformat(snap['finished_at'])
    deadline=start.replace(hour=14,minute=50,second=0,microsecond=0)
    verified=args.verified=='true'
    metrics=dict(trade_date=snap['trade_date'],session=snap['session'],run_id=snap['run_id'],
        fetched_at=snap['fetched_at'],finished_at=snap['finished_at'],
        collection_seconds=(finish-start).total_seconds(),
        public_files_verified_at=now.isoformat() if verified else None,
        collection_to_public_verification_seconds=(now-start).total_seconds() if verified else None,
        target_deadline=deadline.isoformat(),publication_deadline_met=bool(verified and snap['status']=='complete' and now<deadline),
        records=snap['records'],expected_count=snap.get('expected_count'),
        complete=snap['status']=='complete',sha256_public_verified=verified,
        gpt_first_query_at=None,note='公开下载校验完成时间不代表GPT分析或用户收到报告的时间。')
    path=root/'delivery-metrics.json'
    path.write_text(json.dumps(metrics,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(metrics,ensure_ascii=True))


if __name__=='__main__':main()
