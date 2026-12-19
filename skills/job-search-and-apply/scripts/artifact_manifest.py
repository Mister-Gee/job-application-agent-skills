"""Fingerprint application files and detect changes; does not record consent or send."""
import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path


def fingerprint(path):
    path = Path(path).resolve(strict=True)
    if not path.is_file():
        raise ValueError(f'Not a file: {path}')
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b''):
            digest.update(chunk)
    return {'path': str(path), 'size_bytes': path.stat().st_size,
            'sha256': digest.hexdigest()}


def create(job_id, paths, output):
    output = Path(output).resolve()
    files = [fingerprint(p) for p in paths]
    if any(Path(f['path']) == output for f in files):
        raise ValueError('Manifest output cannot overwrite an input artifact')
    result = {'schema_version': 1, 'job_id': job_id,
              'created_at': datetime.now(timezone.utc).isoformat(), 'files': files}
    output.parent.mkdir(parents=True, exist_ok=True)
    # Exclusive create preserves any previous material/review record.
    with output.open('x', encoding='utf-8') as stream:
        json.dump(result, stream, ensure_ascii=False, indent=2)
        stream.write('\n')
    return result


def verify(manifest):
    record = json.loads(Path(manifest).read_text(encoding='utf-8'))
    if record.get('schema_version') != 1 or not record.get('job_id') or not record.get('files'):
        raise ValueError('Unsupported or empty artifact manifest')
    issues = []
    for expected in record['files']:
        try:
            actual = fingerprint(expected['path'])
            if any(actual[k] != expected[k] for k in ['sha256', 'size_bytes']):
                issues.append({'path': expected['path'], 'issue': 'changed'})
        except (OSError, ValueError):
            issues.append({'path': expected['path'], 'issue': 'missing_or_unreadable'})
    return issues


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    write = commands.add_parser('create')
    write.add_argument('--job-id', required=True)
    write.add_argument('--out', type=Path, required=True)
    write.add_argument('files', nargs='+', type=Path)
    check = commands.add_parser('verify')
    check.add_argument('manifest', type=Path)
    args = parser.parse_args()
    try:
        if args.command == 'create':
            result = create(args.job_id, args.files, args.out)
            print(json.dumps({'created': str(args.out), 'files': len(result['files'])}))
            return 0
        issues = verify(args.manifest)
        print(json.dumps({'unchanged': not issues, 'issues': issues}))
        return 1 if issues else 0
    except (OSError, ValueError, KeyError, TypeError) as exc:
        parser.exit(2, f'Error: {exc}\n')


if __name__ == '__main__':
    raise SystemExit(main())
