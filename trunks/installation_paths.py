"""Installation paths shared by the independently packaged Trunks (ARC-5)."""

from pathlib import Path

INSTALLATION_LAYOUT = 2


def installation_root(home: Path | None = None) -> Path:
    return (Path.home() if home is None else home) / ".arbol"


def runtime_folder(home: Path | None = None) -> Path:
    return installation_root(home) / "runtime"


def migration_manifest(bin_dir: Path) -> Path:
    """The migration list of the installed Backend. The command `arbol` in the commands folder is a link to the
    entry of the Backend's Installed Build, and that Build keeps the list in its `database` folder."""
    return (bin_dir / "arbol").resolve().parents[1] / "database/migrations.toml"
