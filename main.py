import os
from pathlib import Path

PROGRAM = """let input = '';
process.stdin.setEncoding('utf8');
process.stdin.on('data', chunk => { input += chunk; });
process.stdin.on('end', () => {
  const firstById = new Map();
  for (const record of input.trim() ? JSON.parse(input) : []) {
    if (!firstById.has(record.id)) firstById.set(record.id, record);
  }
  const sorted = [...firstById.values()]
    .sort((a, b) => (a.id < b.id ? -1 : a.id > b.id ? 1 : 0));
  process.stdout.write(JSON.stringify(sorted) + '\\n');
});
"""


def main() -> None:
    assert len(PROGRAM) <= 1000, len(PROGRAM)
    out_dir = Path(
        os.environ.get("OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(PROGRAM, encoding="utf-8")
    print(PROGRAM, end="")


if __name__ == "__main__":
    main()
