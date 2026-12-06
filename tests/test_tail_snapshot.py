from datetime import datetime
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch
from collector.market_snapshot import TZ, session_for, parse_quote, capture, archive_snapshot
from collector.snapshot_public import make_files
from collector.snapshot_recover import recover
from test_market_snapshot import quote_fields


class TailSnapshotTests(unittest.TestCase):
    def test_independent_tail_warmup_preserves_original_close_warmup(self):
        from collector.cloud_wait import seconds_until_capture
        now=datetime(2026,11,16,14,40,tzinfo=TZ)
        self.assertEqual(seconds_until_capture(now,'tail'),300)
        self.assertEqual(seconds_until_capture(now,'close'),1200)
        self.assertEqual(seconds_until_capture(now,'auto'),1200)

    def test_window_and_legacy_auto_compatibility(self):
        for h, m, expected in [(14,44,None),(14,45,'tail'),(14,49,'tail'),(14,50,None),(15,0,None)]:
            now = datetime(2026,11,16,h,m,tzinfo=TZ)
            self.assertEqual(session_for(now,'tail'),expected)
        self.assertIsNone(session_for(datetime(2026,11,16,14,45,tzinfo=TZ),'auto'))
        self.assertEqual(session_for(datetime(2026,11,16,15,tzinfo=TZ),'auto'),'close')

    def test_no_midday_close_or_future_quote_can_fill_tail(self):
        fetched = datetime(2026,11,16,14,49,59,tzinfo=TZ)
        for stamp, valid in [('20261116113000',False),('20261116144459',False),
                             ('20261116144500',True),('20261116144959',True),
                             ('20261116145000',False),('20261116150000',False)]:
            row = parse_quote('sh600000',quote_fields(stamp=stamp),'2026-11-16','tail',fetched)
            self.assertEqual(not row['validation_errors'],valid)

    def test_tail_end_to_end_isolated_archive_export_recovery_and_timing(self):
        now = datetime(2026,11,16,14,45,tzinfo=TZ)
        class Client:
            def __init__(self,*a,**k): pass
            def call(self,*a,**k): return [{'trade_date':'2026-11-16'}]
        fields = '~'.join(quote_fields(stamp='20261116144500'))
        requester = SimpleNamespace(get=lambda *a,**k: SimpleNamespace(
            content=('v_sh600000="'+fields+'";').encode('gb18030'),raise_for_status=lambda:None))
        with tempfile.TemporaryDirectory() as folder:
            originals = []
            for session in ['midday','close']:
                path,_ = archive_snapshot(folder,dict(trade_date='2026-11-16',session=session,run_id='old',status='complete',rows=[]))
                p=path.parent.parent/'latest.json'; originals.append((p,p.read_bytes()))
            with patch('collector.market_snapshot.load_rosters',return_value=(['sh600000'],[])):
                snap=capture(folder,'tail',now,Client,requester,lambda:now.replace(second=2))
            self.assertEqual(snap['status'],'complete')
            self.assertEqual(snap['coverage_ratio'],1)
            self.assertEqual(snap['timing']['collection_seconds'],2)
            self.assertTrue(snap['timing']['collection_deadline_met'])
            self.assertIsNone(snap['timing']['publication_deadline_met'])
            for p,content in originals:self.assertEqual(p.read_bytes(),content)
            files,manifest=make_files(snap,'13292123385/a-share-market-data')
            self.assertIn('market/tail/latest.json',files)
            self.assertNotIn('market/midday/latest.json',files)
            self.assertNotIn('market/close/latest.json',files)
            self.assertEqual(recover(folder,'2026-11-16','tail')['run_id'],snap['run_id'])
            self.assertEqual(manifest['timing'],snap['timing'])

    def test_finished_after_goal_reports_miss_without_faking_time(self):
        # All data may be complete while delivery/collection misses the target.
        now=datetime(2026,11,16,14,50,tzinfo=TZ)
        self.assertIsNone(capture(session='tail',now=now))
