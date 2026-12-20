"""Select reproducible random pages for a Word preview, without file writes."""

import argparse
import json
import math
import random
import secrets


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--pages', type=int, required=True, help='Total rendered pages')
    parser.add_argument('--seed', type=int, help='Reuse a prior seed for the same sample')
    args = parser.parse_args()
    if args.pages < 1:
        parser.error('--pages must be a positive integer')
    count = min(args.pages, max(2, min(5, math.ceil(args.pages * 0.1))))
    seed = args.seed if args.seed is not None else secrets.randbits(64)
    selected = sorted(random.Random(seed).sample(range(1, args.pages + 1), count))
    print(json.dumps({
        'total_pages': args.pages,
        'sample_size': count,
        'sample_pages': selected,
        'seed': seed,
    }))


if __name__ == '__main__':
    main()
