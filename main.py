"""Copy the adjacent entry file to the configured output directory."""

from pathlib import Path
import os


def _copy_entry(source: Path, destination: Path) -> None:
    """Preserve the entry bytes and make the resulting file readable by everyone."""
    destination.write_bytes(source.read_bytes())
    destination.chmod(0o644)


# Locate the source beside this script, regardless of the launcher's working directory.
script_dir = Path(__file__).resolve().parent
source = script_dir / "line.txt"
output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
entry = output_dir / "entry.txt"
# Copy the original bytes unchanged, including the final newline.
_copy_entry(source, entry)
