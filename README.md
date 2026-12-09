# Arbol Trunk

This repository holds Arbol 2's Trunks, each in its own `trunks/<code name>/` folder. The [Trivial Trunk](trunks/trivial/README.md) is the default: one Driver run for each Chat Exchange, using the route it is handed. It implements Root Contract 1 and runs independently of the Root manager.

| | |
|---|---|
| Package | `@sylvan-stack/arbol-trunk` 1.0.0 |
| Artifact corpus | `~/Artifacts/arbol-trunk` (GitHub `sylvan-stack/arbol-trunk-artifacts`) |

## Building and installing

A Build is one numbered packaging of a Trunk. A **Candidate** is a Build made for testing. The **Installed Build** (the Installation) is the Build in use.

```sh
trunks/steady/scripts/build                       # prints the Candidate folder
trunks/steady/scripts/install <candidate-folder>  # makes it the Installed Build
trunks/steady/scripts/install "$(trunks/steady/scripts/build)"
arbol-trunk list
```

`trunks/trivial/scripts/` holds the same two commands for the Trivial Trunk. `build` reads the Trunk's `arbol-build.json`, runs the static checks (ruff and mypy), packages the working tree into `~/Builds/arbol-candidates/arbol-trunk/<code name>/<build>/` and verifies the package's file manifest. Each package carries checksum-pinned CPython 3.14.8, locked binary psycopg, its source and tests, and a file manifest. Its entry runs its own isolated interpreter. A Build runs no tests.

`install` moves the Candidate to `~/.arbol/installed/arbol-trunk/<code name>/<build>/` and links `~/.arbol/bin/arbol-trunk-<code name>` to its entry. `arbol-trunk [<code name>] [-v <build>] <command>`, a command of the `arbol` repository, runs the installed Trunk that fits the installed database. A Candidate runs from its own folder. Both Trunks use `~/.arbol/runtime/` for admission and pending Exchanges. Steady starts on schema compatibility version 1 from revision 1 and persists phase details starting at revision 4.

See the [Trivial Trunk README](trunks/trivial/README.md) for development and offline checks. The [specification](https://github.com/sylvan-stack/arbol-trunk-artifacts/blob/main/trunks/trivial/specs/00-the-trivial-trunk.md) defines the behavior.

## Sylvan Stack 2

| Repository | Package | Version | Artifact corpus | Artifact repository |
|---|---|---|---|---|
| `arbol` | `@sylvan-stack/arbol` | 2.0.0 | `~/Artifacts/arbol` | `sylvan-stack/arbol-artifacts` |
| `arbol-root` | `@sylvan-stack/arbol-root` | 1.0.0 | `~/Artifacts/arbol-root` | `sylvan-stack/arbol-root-artifacts` |
| `arbol-trunk` | `@sylvan-stack/arbol-trunk` | 1.0.0 | `~/Artifacts/arbol-trunk` | `sylvan-stack/arbol-trunk-artifacts` |
| `arbol-antigravity-driver` | `@sylvan-stack/arbol-antigravity-driver` | 1.0.0 | `~/Artifacts/arbol-antigravity-driver` | `sylvan-stack/arbol-antigravity-driver-artifacts` |
| `arbol-claude-driver` | `@sylvan-stack/arbol-claude-driver` | 1.0.0 | `~/Artifacts/arbol-claude-driver` | `sylvan-stack/arbol-claude-driver-artifacts` |
| `arbol-codex-driver` | `@sylvan-stack/arbol-codex-driver` | 1.0.0 | `~/Artifacts/arbol-codex-driver` | `sylvan-stack/arbol-codex-driver-artifacts` |
| `arbol-browser` | `@sylvan-stack/arbol-browser` | 1.0.0 | `~/Artifacts/arbol-browser` | `sylvan-stack/arbol-browser-artifacts` |
| `mycel` | `@sylvan-stack/mycel` | 2.0.0 | `~/Artifacts/mycel` | `sylvan-stack/mycel-artifacts` |
| `arbol-pi-driver` | `@sylvan-stack/arbol-pi-driver` | 1.0.0 | `~/Artifacts/arbol-pi-driver` | `sylvan-stack/arbol-pi-driver-artifacts` |
| `workspace-ledger` | `workspace-ledger` (planned) | 1.0.0 | `~/Artifacts/sylvan-stack/repos/workspace-ledger` | `sylvan-stack/workspace-ledger-artifacts` |
