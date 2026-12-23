# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///

import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
SKILLS = (
    "suji-workflow",
    "suji-plan",
    "suji-write",
    "suji-review",
)


def check_equal(source: Path, target: Path) -> None:
    if source.read_bytes() != target.read_bytes():
        raise SystemExit(f"File mismatch: {source} and {target}")


def main() -> None:
    cache = subprocess.check_output(["npm", "config", "get", "cache"], text=True).strip()
    with TemporaryDirectory() as tmp:
        installer_home = Path(tmp)
        project = installer_home / "project"
        project.mkdir()
        env = dict(
            os.environ,
            HOME=tmp,
            CODEX_HOME=str(Path(tmp) / ".codex"),
            CLAUDE_CONFIG_DIR=str(Path(tmp) / ".claude"),
            npm_config_cache=cache,
            DISABLE_TELEMETRY="1",
        )
        subprocess.run(
            [
                "npx", "--yes", "skills@1.12.2", "add", str(ROOT),
                "-g", "-a", "claude-code", "codex", "-y",
            ],
            cwd=project,
            env=env,
            check=True,
        )
        for name in SKILLS:
            source = ROOT / "skills" / name
            for agent in (".agents", ".claude"):
                installed = installer_home / agent / "skills" / name
                for filename in ("SKILL.md", "agents/openai.yaml"):
                    check_equal(source / filename, installed / filename)
    print("Claude Code and Codex install checks passed.")


if __name__ == "__main__":
    main()
