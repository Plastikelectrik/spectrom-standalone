#!/usr/bin/env python3
# z80fix.py <file>... — JSSpeccy 3.2.0 bug: an UNCOMPRESSED version-1 .Z80 snapshot was loaded 30 bytes off (the page views
# were built on the whole file buffer from offset 0, i.e. starting in the header), so the game crashed. Fix: copy the block.
# Works on the runtime source (snapshot.js) and on the minified bundle (jsspeccy.js). Idempotent; aborts if nothing matches.
import sys
PAIRS = [('return new Uint8Array(data, fileOffset, unpackedLength);', 'return new Uint8Array(data, fileOffset, unpackedLength).slice();   /* SPECTROM: own buffer (v1 pages use .buffer) */'),
         ('return new Uint8Array(e,t,n)}function Dr(', 'return new Uint8Array(e,t,n).slice()}function Dr(')]
for f in sys.argv[1:]:
    s = open(f, encoding='utf-8').read()
    if any(new in s for _, new in PAIRS): print('already fixed:', f); continue
    hits = [(o, n) for o, n in PAIRS if s.count(o) == 1]
    if len(hits) != 1: sys.exit('ABORT: pattern not found exactly once in ' + f)
    o, n = hits[0]; open(f, 'w', encoding='utf-8').write(s.replace(o, n)); print('fixed:', f)
