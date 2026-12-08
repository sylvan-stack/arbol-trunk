"""Installation paths shared by the independently packaged Trunks (ARC-5)."""

from pathlib import Path

INSTALLATION_LAYOUT = 2


def installation_root(home: Path | None = None) -> Path:
    return (Path.home() if home is None else home) / ".arbol"


def runtime_folder(home: Path | None = None) -> Path:
    return installation_root(home) / "runtime"


def migration_manifest(home: Path, bin_dir: Path) -> Path:
    """The schema reader installed alongside the build CLI, including custom isolated installations."""
    root = installation_root(home)
    library = root / "tools/arbol-builds" if bin_dir == root / "bin" else bin_dir / ".arbol-builds"
    return library / "schema/migrations.toml"
