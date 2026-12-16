#!/usr/bin/env python3
"""Read-only NRO header and transfer check. Not an execution test."""
import argparse
import hashlib
import json
import struct
from pathlib import Path


def inspect(path):
    if not path.is_file():
        raise ValueError('Expected a regular file: ' + path.name)
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        header = stream.read(128)
        if len(header) < 128 or header[16:20] != b'NRO0':
            raise ValueError('Missing or truncated NRO0 header: ' + path.name)
        image_size = struct.unpack_from('<I', header, 24)[0]
        stream.seek(0)
        size = 0
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            size += len(block)
            digest.update(block)
    if not 128 <= image_size <= size:
        raise ValueError('Invalid NRO image length: ' + path.name)
    return {'file': path.name, 'bytes': size, 'image_bytes': image_size,
            'sha256': digest.hexdigest()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('nro', type=Path)
    parser.add_argument('--readback', type=Path, help='Independent copy read back from the device')
    args = parser.parse_args()
    report = {'local': inspect(args.nro), 'match': None}
    if args.readback:
        if args.readback.samefile(args.nro):
            raise ValueError('Readback cannot be the same file')
        report['readback'] = inspect(args.readback)
        report['match'] = report['local']['sha256'] == report['readback']['sha256']
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 1 if report['match'] is False else 0


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except (ValueError, OSError) as error:
        raise SystemExit(str(error))
