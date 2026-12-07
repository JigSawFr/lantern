# Releases

No version of the text is released yet (the draft is not tagged). What follows is how releases are built and checked once they are.


Each version of the text is released on a tag `spec-v<version>`
(SPEC.md § 3.6): SPEC.md, `openapi.yaml`, and zips of the schemas, the
examples, the test vectors and the conformance suite, one zip of them all,
and their SHA-256 sums. The release workflow builds them reproducibly from
the tag and has GitHub attest their provenance; to check a file:

```sh
gh attestation verify lantern-0.11.zip --repo boreale-labs/lantern
sha256sum --check --ignore-missing SHA256SUMS
```

`python3 tools/release.py --out dist` writes the same files locally. Each
schema's `$id` is its stable address,
`https://lantern.boreale.dev/schemas/v1/<name>.json`.

# Figures


The specification's flows are drawn on [the site](https://lantern.boreale.dev/spec/?utm_source=github&utm_medium=readme); the same drawings are here, as files to reuse (MIT, like the code), generated from `tools/diagrams.py` (`python3 tools/diagrams.py write`).

![From finding a server to the first signed call: discovery, handshake, pairing with a QR code, key pinning, then signed calls.](../figures/connect.svg)

[The features and their scopes](../figures/features.svg) ·
[signed requests](../figures/signed.svg) ·
[invitations](../figures/invitation.svg) ·
[homebrew signatures](../figures/homebrew.svg) ·
[requests](../figures/requests.svg) ·
[status codes](../figures/errors.svg) ·
[backing up and restoring a save](../figures/saves.svg) ·
[end-to-end encrypted saves](../figures/saves_e2e.svg) ·
[events](../figures/events.svg) ·
[peers](../figures/peers.svg) ·
[differential updates](../figures/deltas.svg) ·
[sync](../figures/sync.svg) ·
[static libraries](../figures/static.svg) ·
[the threat model](../figures/threats.svg)
