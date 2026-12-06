"""Verify the publicly readable bytes, date, session and complete row set, without login."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
import hashlib
import io
import json
import time

import requests
from .delivery_http import request, checked_download


def verify(repository, session, expected_day=None, expected_run=None):
    root = 'https://raw.githubusercontent.com/' + repository + '/main/'
    path = ('market/archive/' + expected_day + '/' + session + '/' + expected_run + '/manifest.json'
            if expected_day and expected_run else 'market/' + session + '/latest.json')
    urls = ['https://' + repository.split('/')[0] + '.github.io/' + repository.split('/')[1] + '/' + path,
            root + path]
    # A clean session: never attach private GitHub credentials to public URLs.
    client = requests.Session()
    manifest = None
    for attempt in range(6):
        for url in urls:
            response = request(client, 'GET', url, params={'v': time.time_ns()}, timeout=30)
            if response.ok:
                candidate = response.json()
                if (not expected_day or candidate['trade_date'] == expected_day) and (not expected_run or candidate['run_id'] == expected_run):
                    manifest = candidate
                    break
        if manifest is not None:
                break
        time.sleep(5)
    else:
        raise ValueError('public manifest missing, outdated or not the published run')
    if manifest['session'] != session:
        raise ValueError('public session mismatch')
    counts = {}
    complete_codes = None
    for name, meta in manifest['files'].items():
        data = checked_download(client, meta['url'], meta['sha256'], params={'v': time.time_ns()}, timeout=45)
        data.raise_for_status()
        if hashlib.sha256(data.content).hexdigest() != meta['sha256']:
            raise ValueError('public bytes checksum mismatch: ' + name)
        rows = data.json()['rows'] if name.endswith('.json') else list(csv.DictReader(io.StringIO(data.content.decode('utf-8'))))
        codes = [row['代码'] for row in rows]
        if len(codes) != manifest['records'] or len(codes) != len(set(codes)):
            raise ValueError('public records missing or duplicated')
        if complete_codes is not None and set(codes) != complete_codes:
            raise ValueError('public JSON/CSV contain different codes')
        complete_codes = set(codes)
        counts[name] = len(rows)
    if sum(c['records'] for c in manifest['chunks']) != manifest['records']:
        raise ValueError('public chunk record count mismatch')
    def check_chunk(chunk):
        data = checked_download(requests.Session(), chunk['url'], chunk['sha256'], params={'v': time.time_ns()}, timeout=30)
        data.raise_for_status()
        if hashlib.sha256(data.content).hexdigest() != chunk['sha256']:
            raise ValueError('public chunk checksum mismatch')
        rows = list(csv.DictReader(io.StringIO(data.content.decode('utf-8'))))
        if len(rows) != chunk['records']:
            raise ValueError('public chunk actual row count mismatch')
        return [row['代码'] for row in rows]
    with ThreadPoolExecutor(max_workers=4) as executor:
        chunk_codes = [code for batch in executor.map(check_chunk, manifest['chunks']) for code in batch]
    if len(chunk_codes) != manifest['records'] or len(chunk_codes) != len(set(chunk_codes)) or set(chunk_codes) != complete_codes:
        raise ValueError('public chunks do not reproduce the full market')
    print(json.dumps(dict(trade_date=manifest['trade_date'], session=session, status=manifest['status'],
                          expected=manifest['expected_count'], files_verified=counts,
                          chunks_verified=len(manifest['chunks']), anonymous=True), ensure_ascii=True), flush=True)
    return manifest


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--session', required=True, choices=('midday', 'tail', 'close'))
    parser.add_argument('--date')
    parser.add_argument('--run-id')
    parser.add_argument('--repository', default='13292123385/a-share-market-data')
    args = parser.parse_args()
    manifest = verify(args.repository, args.session, args.date, args.run_id)
    if manifest['status'] != 'complete':
        raise SystemExit(2)


if __name__ == '__main__':
    main()
