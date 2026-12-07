<div align="center">

<img src=".github/readme/banner.png" alt="Lantern" width="100%">

### Lantern — An open protocol for game library servers

**Lantern&nbsp;·&nbsp;protocol&nbsp;·&nbsp;game&nbsp;libraries**

[![conformance](https://github.com/boreale-labs/lantern/actions/workflows/conformance.yml/badge.svg)](https://github.com/boreale-labs/lantern/actions/workflows/conformance.yml)
[![status: Draft](https://img.shields.io/badge/status-Draft-orange.svg)](SPEC.md)
[![license: MIT and CC BY 4.0](https://img.shields.io/badge/license-MIT%20%2B%20CC%20BY%204.0-blue.svg)](#-license-and-credits)

[**Specification**](SPEC.md) ·
[**Try&nbsp;the&nbsp;demo&nbsp;library**](https://lantern.boreale.dev/demo/?utm_source=github&utm_medium=readme) ·
[**Documentation**](https://lantern.boreale.dev/?utm_source=github&utm_medium=readme) ·
[**Start&nbsp;here**](https://lantern.boreale.dev/start/?utm_source=github&utm_medium=readme)

</div>

---

Lantern is an open, versioned protocol between the game library servers people run at home for their own games and the homebrews and apps that read them, on every platform [Aurore](https://aurore.boreale.dev/?utm_source=github&utm_medium=readme) runs on: browse the library, download with integrity checks, read what the server knows about each game, install homebrew and game ports, keep save backups and cheats.

> [!WARNING]
> **Draft.** The text may still change before 1.0. Comments and issues are welcome, from client and server authors especially.

## ✨ Features

- 📜 **[The specification](SPEC.md)** — REST and JSON, versioned by path (`/v1/`) and by a `schema` in every document, so a client and a server of different ages keep working together. [On the site](https://lantern.boreale.dev/spec/?utm_source=github&utm_medium=readme).
- 🎮 **Every platform Aurore runs on** — Nintendo Switch, New 3DS, PS Vita, PS4, Android, iOS and tvOS, Windows, macOS, Linux and the browser: a core that knows no platform, and a profile per platform in Annex A.
- 🔐 **A token per device** — approved on the server, bound to a key made at pairing, every request signed (RFC 9421), pairing by QR code, invitations; no password ever on the device.
- 📦 **Downloads checked by SHA-256** — sent with every file and verified before installing; resumable, with differential updates.
- 🕹️ **Game data, homebrew and game ports** — genres, ratings, summaries and images; packages with a manifest, requirements a client checks, optional author signatures.
- 💾 **Save backups and cheats** — resumable, optionally end-to-end encrypted; cheat sets per game version.
- 📡 **Events, sync and the LAN** — changes pushed as Server-Sent Events, wishes and installs synced with consent, files shared between paired consoles.
- 🗂️ **Static libraries** — the read routes as plain files, for GitHub Pages, a NAS or a USB key.
- 🛡️ **A parental control on the server** — a rating cap carried by the token hides what is rated above it, everywhere.
- ✅ **A conformance suite** — requirement ids, [conformance levels](https://lantern.boreale.dev/conformance/?utm_source=github&utm_medium=readme) and the "Lantern compatible" badge.

→ Everything else: [what each draft adds](docs/features.md).

## 🎮 Try it first

- The [demo library](https://lantern.boreale.dev/demo/?utm_source=github&utm_medium=readme), a static library of fictional games to point a client at.
- The [document checker](https://lantern.boreale.dev/check/?utm_source=github&utm_medium=readme): paste a handshake or any other document and check it, in your browser, against the schemas.
- The [reference server](server/lantern_server.py) (Python, standard library only), on a folder of packages:

```sh
python3 -m server --library ~/games
```

## 📦 Install

Lantern is a text, not a program: nothing to install. Implementing it takes the [JSON Schemas](schemas/v1/), the [OpenAPI description](openapi.yaml), the [test vectors](vectors/) and the [conformance suite](conformance/run.py), all to be released with each version of the text (no version is released yet; [how releases will be built and checked](docs/releases-and-figures.md)). Client and server libraries are in [lantern-sdk](https://github.com/boreale-labs/lantern-sdk) (coming soon), and [PlayShelf](https://shelf.boreale.dev/?utm_source=github&utm_medium=readme) will be the first client.

## 📖 Documentation

- [lantern.boreale.dev](https://lantern.boreale.dev/?utm_source=github&utm_medium=readme): the specification, the guides for server and client authors, the requirements, the implementations.
- In this repository: [`SPEC.md`](SPEC.md) · [what each draft adds](docs/features.md) · [conformance suite, reference server and test vectors](docs/conformance.md) · [releases and figures](docs/releases-and-figures.md).

## 🤝 Contributing

Issues and pull requests are welcome: see [CONTRIBUTING.md](CONTRIBUTING.md), which also says how to propose a change to the protocol. A security flaw is reported privately, as [SECURITY.md](SECURITY.md) says. Everyone follows the [code of conduct](CODE_OF_CONDUCT.md).

## 🧭 How it's made

[![Human-led, AI-assisted](https://raw.githubusercontent.com/boreale-labs/boreale/main/branding/badge-ai.svg)](https://boreale.dev/how/?utm_source=github&utm_medium=readme)

Lantern is built by [JigSawFr](https://github.com/JigSawFr), a full-stack
engineer who has shipped production software for years, with AI coding
assistants as part of the toolbox.

- **I decide**: architecture, scope, what ships and what doesn't.
- **AI helps write**: first drafts of code and tests, docs, and the translations.
- **I review everything**: every change is read, tested and signed before it reaches `main`.

Nothing in the specification, the suite or the reference server calls an AI service. More on [boreale.dev](https://boreale.dev/how/?utm_source=github&utm_medium=readme).

## 📜 License and credits

- The specification's text: [CC BY 4.0](LICENSES/CC-BY-4.0.txt).
- Everything else (schemas, OpenAPI description, examples, conformance suite, reference server): [MIT](LICENSES/MIT.txt), so that any server or client, under any licence, can implement the protocol and copy its schemas as they are.

Only an implementation that passes the conformance suite at a level may call itself "Lantern compatible" and show the badge, with that level (SPEC.md § 17).

Not affiliated with or endorsed by Nintendo, Sony, Google, Apple or Microsoft. The names of their platforms are their trademarks.
