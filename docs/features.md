# What each draft adds

The protocol's features, version by version, moved out of the README. [SPEC.md](../SPEC.md) is the text; its "Changes" says what each version settled. Draft numbers here are history, not the current version.

- **[The specification](../SPEC.md)**: REST and JSON, versioned by path (`/v1/`)
  and by a `schema` in every document, so a client and a server of
  different ages keep working together.
- **Every platform Aurore runs on**: Nintendo Switch, New 3DS, PS Vita,
  PS4, Android, iOS and tvOS, Windows, macOS, Linux and the browser. A core
  that knows no platform, and a profile per platform in Annex A: the
  Switch's complete, the 3DS's, the Vita's, the PS4's, Android's and
  Linux's (one platform for computers and handhelds alike) as drafts to be
  reviewed, the others open.
- **What 0.3 adds**, each family optional and declared:
  - **game data** (`titles`): genres, players, age ratings, a localized
    summary and images, read a hundred at a time;
  - **homebrew**, game ports included: packages with a manifest that says
    where each file goes, nothing written elsewhere without the user's
    consent, an optional author signature pinned per homebrew, a package
    per architecture, shelves by kind and genre, and requirements (C
    library, graphics, memory, screen) a client checks before offering a
    package; a port names the files the user supplies from their own copy
    of the game, which Lantern never serves;
  - **save backups**, resumable, checked by SHA-256 when they arrive;
  - **cheats**, several sets per game version, in each platform's format.
- **A protocol of its own**, compatible with no earlier one by design:
  nothing in it is kept for the sake of the protocols in use before it.
- **What 0.4 adds**:
  - **tokens bound to the device**: a key made at pairing, and every request
    signed with it (RFC 9421), so that a token copied off a console works
    nowhere else; pairing by **QR code**;
  - **invitations** (a link or a code, for a few devices, for a while) and
    a small **administration API** under the `admin` scope, to approve a
    console from a phone; a **rating cap** carried by a token, which hides
    what is rated above it everywhere, as a parental control on the server;
  - an **id for every requirement** (`L-5.2-3`), which the suite's checks
    name, a **threat model**, **conformance levels** (`Lantern Core`,
    `+titles`, `+homebrew`, `+saves`, `+cheats`, `+requests`, `+admin`) and
    the "Lantern compatible" badge, `Deprecation` and `Sunset` and how the
    text changes, **test vectors** for libraries ([`vectors/`](../vectors/)),
    and guidelines for clients (Annex B);
  - errors and the server's message in the client's language, compressed
    JSON, Atlas ids, installed sizes, and withdrawing one's own request.
- **What 0.5 adds**, four optional families, each declared:
  - **events**: what changes, pushed as Server-Sent Events whose ids are
    `changes` tokens, so that `Last-Event-ID` resumes where `changes?since=`
    would, each caller seeing only what it may read; long polling for a
    console that sleeps; made for a console in the background and a home
    automation integration;
  - **sharing on the LAN**: a file is its SHA-256, so a mirror the server
    names, or a paired console that holds it (a **peer**), may serve it;
    a peer serves only to the holders of a **grant** its server signed, and
    the client checks every byte as it does the server's;
  - **sync** of a user's wishes and of what each console has installed,
    only with their consent, merged item by item, and deleted at once;
  - **end-to-end encrypted save backups**: XChaCha20-Poly1305 in chunks,
    resumable, a key the server never sees, carried by a recovery phrase or
    a QR code;
  - **static libraries**: the read routes as plain files, for GitHub Pages,
    a NAS or a USB key, which the reference server exports;
  - deleting an account, DNS-SD on the reference server, the ids of every
    profile in the schemas, and what 1.0 waits for (Annex C).
- **What 0.6 settles and adds**, to ready the text for 1.0:
  - **a core with no open question**: I-JSON documents, times in UTC with
    `Z`, lower-case digests, names compared by Unicode's caseless match,
    empty pages; paths without redirects, each query parameter once, empty
    values absent, unknown ones ignored, `HEAD` on every `GET` route;
    `If-Range` and `If-None-Match` as HTTP says; each settled point in
    SPEC.md's Changes, and Annex C's list of open questions empty for the
    core;
  - **requests decided**: an admin declines one, with a reason its
    requester reads, or marks it done; their states as a table, and an
    event at each change;
  - **a released, attested text**: each version a release of SPEC.md, the
    schemas, examples, vectors, `openapi.yaml` and the suite, with SHA-256
    sums and build provenance attestations (below);
  - a suite that reads the mirrors' bytes (`--fetch-mirrors`) and fills a
    peer's slots, and unit tests that run in a few minutes.
- **Next (not numbered yet)**: the Switch's `nup`, a package that a launcher on the console runs from the SD
  card: the format `nup`, the `requires` token `sd-launcher`, and how a client places it (under `/Games/`, in parts
  under 4 GiB on FAT32) instead of installing it. Additions only: `schema` stays 1.
- **What 0.11 adds**: TLS 1.2 at least on both sides, `Strict-Transport-Security` for a server that browsers
  reach, a `uid` that is a random UUID of version 4 or 7 in lower case, and `immutable` for what an address names
  by its SHA-256; the suite checks them. Annex E says that no name is registered with IANA.
- **What 0.10 added**: nothing to the protocol; the text names the RFCs it relies on where it uses them, and
  Annex E lists them with what each is used for.
- **What 0.9 added**: `requires` and `includes` on an app (what a device must
  provide to install it, and the versions of the game its package already
  contains), variants of one game that share an `app_id` and a
  `version_code`, a `format` filter on the listing, and `formats` and
  `satisfies` in what is missing, so that a server leaves out what a device
  cannot install. Additions only: `schema` stays 1.
- **What 0.8 adds**: Annex D, a reading guide (what to read first for a static
  client, a client with accounts, a homebrew installer, a server, a peer…), a
  glossary and a checklist of the requirements that protect a client and a
  server; and Annex C's state of each part of the text. Nothing in the
  protocol changes.
- **What 0.7 adds**:
  - **differential updates** (`deltas`): a file cut into chunks by a
    content-defined chunker spelled out to the byte, an index per file in
    canonical JSON, and a client that takes from the version it holds the
    chunks that did not change and reads only the others, as ranges of the
    file, from its server, a mirror or a peer; each chunk checked, then the
    whole file; no patch format, nothing computed per request, and static
    libraries hold the indexes too;
  - **browser clients**: the CORS answers a server gives the origins its
    owner allows, a `web` profile (HTTPS only, servers the browser trusts,
    a non-extractable WebCrypto key, static libraries read with simple
    requests), and nothing to install for `web`;
  - canonical JSON as RFC 8785 says, numbers included; a pairing's poll that
    a fast client can no longer lock out; an upload's chunk size on `HEAD`;
    and the suite's `--origin`.
- **What makes it solid**: versioned twice (path and `schema`); a token per
  device, approved on the server, revocable, and no password ever on the
  device; HTTPS everywhere, with the key of a server at home pinned at
  pairing; a SHA-256 for every file, sent with every download and checked
  before installing; features declared instead of guessed; cursor pages,
  errors with real status codes, and nothing hidden: no hardware
  identifier, no proprietary encryption, no server-driven change to the
  client; and a conformance suite.

- **[JSON Schemas](../schemas/v1/)** for every document, with
  [examples](../examples/v1/) and refused ones, and an **[OpenAPI
  description](../openapi.yaml)** of every route; `tools/check_schemas.py`
  checks them, in CI too.

[PlayShelf](https://shelf.boreale.dev/?utm_source=github&utm_medium=readme),
a homebrew package manager for the Nintendo Switch, will be the first
client.
