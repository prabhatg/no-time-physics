"""Validate the publicly revealed simulation coins before a held issue or replay."""
import argparse
import hashlib
import json
import re
from pathlib import Path

LOCKED_CONFIG = 'd70c3ac926ecdd749719f24cb8a6507ca5c203ef76f24efd70b90cb58b8b4ca5'
COINS = {
    'b': 'c447bd40a1c7570ac6e08beae46df467263419d513a7602d688b32c86b3b5c02',
    'a': '9b8d64c8759be3a835971458ee4eea5f27f2ccae48e204f54656f9c6a6785caa',
}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def verify(record, forecast_commit):
    if not re.fullmatch(r'[0-9a-f]{40}', forecast_commit) or record['forecast_commit'] != forecast_commit:
        raise ValueError('coin record must name the published forecast commit')
    for who, public_hash in COINS.items():
        seed, salt = (record[who + suffix] for suffix in ('_seed', '_salt'))
        if not all(re.fullmatch(r'[0-9a-f]{64}', value) for value in (seed, salt)):
            raise ValueError('seed and salt must each use exactly 64 lowercase hexadecimal characters')
        if record[who + '_commitment'] != public_hash or sha(bytes.fromhex(salt + seed)) != public_hash:
            raise ValueError('coin failed its public commitment')
    material = '|'.join(('no-time-physics', 'LAW-0026', 'held-v2', forecast_commit, record['b_seed'], record['a_seed']))
    return sha(material.encode('ascii'))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('seeds', type=Path)
    parser.add_argument('forecast_commit')
    parser.add_argument('--revealed-config', type=Path)
    args = parser.parse_args()
    print('held_seed_material_sha256', verify(json.loads(args.seeds.read_bytes()), args.forecast_commit))
    if args.revealed_config and sha(args.revealed_config.read_bytes()) != LOCKED_CONFIG:
        raise ValueError('revealed configuration differs from the public seal')
