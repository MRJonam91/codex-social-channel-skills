#!/usr/bin/env python3
"""Compare two local snapshots of the same set of X schedule slots."""

import argparse
from collections import defaultdict
from datetime import datetime
import json
from pathlib import Path


OPTIONAL_FIELDS = ('asset_ids', 'place')


def normalize_text(text):
    return text.replace('\r\n', '\n').replace('\r', '\n').strip()


def read_snapshot(path):
    data = json.loads(path.read_text(encoding='utf-8-sig'))
    if not isinstance(data, dict):
        raise ValueError('atteso un oggetto JSON')
    account = data.get('account')
    timezone = data.get('timezone')
    posts = data.get('posts')
    if not isinstance(account, str) or not account.startswith('@') or not account[1:].strip():
        raise ValueError('account deve indicare un handle X con @')
    if not isinstance(timezone, str) or not timezone.strip() or not isinstance(posts, list):
        raise ValueError('servono un fuso orario e una lista posts')

    slots = defaultdict(list)
    for number, post in enumerate(posts, start=1):
        if not isinstance(post, dict) or not isinstance(post.get('text'), str):
            raise ValueError(f'post {number}: attesi un oggetto e un campo text')
        slot = post.get('slot')
        if not isinstance(slot, str) or 'T' not in slot:
            raise ValueError(f'post {number}: serve uno slot ISO con data e ora')
        scheduled = datetime.fromisoformat(slot.replace('Z', '+00:00'))
        if scheduled.utcoffset() is None or scheduled.microsecond:
            raise ValueError(f'post {number}: serve uno slot con offset, senza frazioni di secondo')
        if 'asset_ids' in post and (
            not isinstance(post['asset_ids'], list)
            or any(not isinstance(item, str) or not item for item in post['asset_ids'])
        ):
            raise ValueError(f'post {number}: asset_ids deve essere una lista di identificativi')
        if post.get('place') is not None and not isinstance(post['place'], str):
            raise ValueError(f'post {number}: place deve essere un testo o null')
        slots[scheduled].append(post)
    return account.casefold(), timezone, slots


def compare(expected, observed):
    account, timezone, planned = expected
    active_account, active_timezone, queue = observed
    issues = []
    if account != active_account:
        issues.append({'kind': 'mismatch', 'field': 'account'})
    if timezone != active_timezone:
        issues.append({'kind': 'mismatch', 'field': 'timezone'})
    if issues:
        return {'verified': 0, 'issues': issues}

    verified = 0
    for slot, entries in planned.items():
        display_slot = slot.isoformat()
        if len(entries) != 1:
            raise ValueError(f'lo slot atteso {display_slot} deve essere univoco')
        matching = queue.get(slot, [])
        if not matching:
            issues.append({'slot': display_slot, 'kind': 'missing'})
            continue
        if len(matching) != 1:
            issues.append({'slot': display_slot, 'kind': 'duplicate', 'count': len(matching)})
            continue

        current_issue_count = len(issues)
        target, actual = entries[0], matching[0]
        if normalize_text(target['text']) != normalize_text(actual['text']):
            issues.append({'slot': display_slot, 'kind': 'mismatch', 'field': 'text'})
        for field in OPTIONAL_FIELDS:
            if field in target and field not in actual:
                issues.append({'slot': display_slot, 'kind': 'unverified', 'field': field})
            elif field in target and target[field] != actual[field]:
                issues.append({'slot': display_slot, 'kind': 'mismatch', 'field': field})
        verified += current_issue_count == len(issues)

    for slot in sorted(queue.keys() - planned.keys()):
        issues.append({'slot': slot.isoformat(), 'kind': 'unexpected'})
    return {'verified': verified, 'issues': issues}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('expected', type=Path)
    parser.add_argument('observed', type=Path)
    args = parser.parse_args()
    try:
        result = compare(read_snapshot(args.expected), read_snapshot(args.observed))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return int(bool(result['issues']))


if __name__ == '__main__':
    raise SystemExit(main())
