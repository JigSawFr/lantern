# Conformance suite, reference server and test vectors

Moved out of the README. The suite and the server are the reference of the text (see [SPEC.md](../SPEC.md)).

## Conformance suite and reference server

The **[conformance suite](../conformance/run.py)** checks a server from
outside, against every requirement it can see, and prints the
[conformance levels](https://lantern.boreale.dev/conformance/?utm_source=github&utm_medium=readme)
it reaches: handshake and declared features,
documents against the schemas, the bearer token's challenge (and no Basic
one), pairing's codes, platforms and their filter, cursor pages, what a
device is missing, every app's SHA-256, ranges and `Repr-Digest` on every
file response, titles, homebrew manifests, packages, requirements, filters
and signatures, cheats, requests, resumable saves, errors, limits, signed requests (bad,
stale and replayed signatures refused), compression, languages, the cold
start's budget, and LAN discovery; with `admin`, the administration API,
invitations and their limits, rating caps, and deleting an account; event
streams and long polling, grants and mirrors (their bytes with `--fetch-mirrors`), sync,
encrypted backups, DNS-SD (`--dns-sd`), a peer and its slots (`--peer`), requests
declined and done, the values and routes every server shares (I-JSON, times, `HEAD`,
queries, redirects, `If-Range`, `If-None-Match`), and the rate limits of pairing,
last. Each check says PASS, FAIL,
WARN (a SHOULD) or SKIP, with its SPEC.md section and the requirement ids it
covers; the exit code is 1 when one fails. On a server that offers pairing
it asks for a few real pairing codes, which the server may show to its users
until they expire on their own. With a token, it writes only for a title id
of no game of the library, and deletes what it writes: save backups, a cheat
set, a request, sync items; with `admin`, it also pairs devices and makes
invitations, then revokes them, and with `--admin-writes` makes an account of
its own, which it then deletes. Last, it asks for pairing codes until the
server answers 429, which leaves its address limited for a while. With
`--static`, it checks a static library instead, at an address or in a
folder, and prints `Lantern Static` when it passes.

```sh
pip install -r tools/requirements.txt   # jsonschema, for the schema checks
python3 conformance/run.py https://shelf.example.org/ [--token et_… --key device.key] [--discover 192.168.1.255] \
    [--pin <SPKI SHA-256>] [--dns-sd 192.168.1.10] [--peer http://192.168.1.20:47116/lantern] [--fetch-mirrors] \
    [--origin https://app.example.org]
python3 conformance/run.py --static https://lea.example.org/library/      # or a folder
```

The token is one a device got by pairing, and `--key` the file of the
device's private key (its 32-byte seed, base64) when the token is bound to
it; without them, the suite calls anonymously. A server at home with a self-signed certificate: `--cafile`
its certificate.

The **[reference server](../server/lantern_server.py)** serves a folder of
packages and homebrew, for the platforms with a profile, with the families
`library`, `titles`, `changes`, `homebrew`, `cheats` (writing included),
`saves` and `encrypted_saves`, `requests` (declined or done by an admin),
`events`, `peers`, `sync` and `deltas`, and
`pairing` and `admin` when it has accounts; `sections` stays at 0. Its
docstring says how it reads the folder. Standard library only; a
reference, not a product:

```sh
python3 -m server --library ~/games [--users users.json] \
    [--host 0.0.0.0 --tls-cert cert.pem --tls-key key.pem] [--discovery] [--dns-sd]
python3 -m server --library ~/games --export ~/static-library [--page-size 100]
python3 -m server.peer --folder ~/switch-sd --server https://shelf.example.org/ --token et_… --key device.key
```

- With `--users`, a device pairs: it asks for a code, and the user approves
  it on the server's page, `/pair` (or from an admin app, through the
  administration API), signed in with their name and password, after
  comparing the key's fingerprint the device shows. A device that sent a key
  gets a token bound to it; `--bound-only` refuses the others. Tokens are
  kept hashed in the state file; `--tokens` lists them, `--revoke ID`
  revokes one.
- Without `--tls-cert` and `--tls-key` it speaks plain HTTP, and only on a
  loopback address, for testing.
- `--discovery` answers Lantern's discovery datagram on UDP 47115, and
  `--dns-sd` advertises `_lantern._tcp` over multicast DNS, with the
  standard library alone.
- `--export DIR` writes the library as a static library (SPEC.md § 21),
  with its chunk indexes.
- `--cors-origin ORIGIN` lets the pages of that origin read the server
  (SPEC.md § 2.5); `--deltas-max BYTES` bounds the files it cuts into chunks
  for differential updates (SPEC.md § 22).
- JSON goes compressed when a client asks: with zstd from Python 3.14,
  whose standard library has it, and with **gzip only below 3.14** (never
  br): the suite then warns that a SHOULD (`L-2.1-1`) is not met, and the
  tests check both cases.
- `--heartbeat N` sets `limits.heartbeat` (5 to 60 seconds, 15 by default);
  `--test-heartbeat S`, for tests only, writes heartbeats more often than
  that, so that a run need not wait for one.
- [`server/peer.py`](../server/peer.py) is a reference peer: it shares the
  files of a folder that are its server's, by their SHA-256, with the
  holders of a grant.

`python3 -m unittest discover -s tests` runs the suite against it on a tiny
fictional library, over plain HTTP on loopback and over TLS, in a few
minutes, as the
`conformance` workflow does; the workflow then runs the suite against the
server twice, anonymously and with a token holding every scope, which
`tools/pair_for_ci.py` gets by pairing through `/pair` as a user would,
with a device key.

**[Test vectors](../vectors/)** give the bytes libraries must agree on:
signature bases and signatures of requests, homebrew signatures, SPKI
fingerprints, paths accepted and refused, `version_code` per profile,
requirements' decisions, an app's `requires` and `includes`, rating caps, encrypted backups and recovery
phrases, grants, sync's merge rule, canonical JSON, the static layout, and
chunks and their indexes;
`tools/make_vectors.py` writes them, and the tests check them against the
reference.
