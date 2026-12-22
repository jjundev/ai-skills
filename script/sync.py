from pathlib import Path
import argparse
import os
import shutil
import sys
import tempfile

# Ensure repo root is on sys.path for direct script execution
_REPO_ROOT = Path(__file__).resolve().parent.parent
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

from script.config import UPSTREAMS, UpstreamConfig
from script.common import run_git, get_repo_root, Color


def sync_upstream(config: UpstreamConfig, repo_root: Path, no_commit: bool = False) -> tuple[int, list[str], int]:
    print(Color.bold(f"=== Cloning {config.name} ({config.repo_url}) ==="))
    with tempfile.TemporaryDirectory() as tmp_str:
        tmp_dir = Path(tmp_str)
        clone_path = tmp_dir / "clone"

        code, _, err = run_git(["clone", "--quiet", "--depth", "1", config.repo_url, str(clone_path)], cwd=repo_root)
        if code != 0:
            print(Color.red(f"Error cloning {config.name}: {err}"), file=sys.stderr)
            return 1, [], 0

        _, tag, _ = run_git(["describe", "--tags", "--exact-match"], cwd=clone_path)
        _, sha7, _ = run_git(["rev-parse", "--short=7", "HEAD"], cwd=clone_path)

        synced_skills = []
        warn_count = 0

        print(Color.bold(f"=== Syncing {config.name} skills ==="))
        staging_paths = []

        for skill_name in config.skills:
            upstream_skill = clone_path / "skills" / skill_name
            if not upstream_skill.is_dir():
                print(Color.yellow(f"WARN: {config.name} upstream has no skills/{skill_name} - skipping"), file=sys.stderr)
                warn_count += 1
                continue

            local_target = repo_root / skill_name
            shutil.rmtree(local_target, ignore_errors=True)
            shutil.copytree(upstream_skill, local_target)
            synced_skills.append(skill_name)
            staging_paths.append(skill_name)

            print(f"  • Synced {skill_name}")

        if not synced_skills:
            print(Color.red(f"Nothing synced for {config.name}"), file=sys.stderr)
            return 1, [], warn_count

        if no_commit:
            print(Color.yellow("no_commit=True: files updated, skipping git commit."))
            return 0, synced_skills, warn_count

        print(Color.bold(f"=== Committing changes for {config.name} ==="))
        run_git(["add", "-A", "--"] + staging_paths, cwd=repo_root)

        diff_code, _, _ = run_git(["diff", "--cached", "--quiet"], cwd=repo_root)
        if diff_code == 0:
            print(Color.green(f"✨ All {config.name} skills are already up-to-date."))
            return 0, synced_skills, warn_count

        subject = f"chore: sync {config.name} {tag} ({sha7})" if tag else f"chore: sync {config.name} ({sha7})"
        commit_code, _, commit_err = run_git(["commit", "-q", "-m", subject], cwd=repo_root)
        if commit_code == 0:
            print(Color.green(f"✅ Committed {config.name}: {subject}"))
            return 0, synced_skills, warn_count
        else:
            print(Color.red(f"Failed to commit {config.name}: {commit_err}"), file=sys.stderr)
            return 1, synced_skills, warn_count


def sync_all(repo_root: Path, target: str | None = None, no_commit: bool = False) -> int:
    targets = [target] if target else list(UPSTREAMS.keys())
    total_warns = 0
    any_failed = False

    for name in targets:
        if name in UPSTREAMS:
            code, _, warns = sync_upstream(UPSTREAMS[name], repo_root, no_commit=no_commit)
            total_warns += warns
            if code != 0:
                any_failed = True
        else:
            print(Color.red(f"Unknown upstream target: {name}"), file=sys.stderr)
            any_failed = True

    if total_warns > 0:
        print(Color.yellow(f"\n⚠ {total_warns} allowlisted skill(s) missing upstream across syncs"), file=sys.stderr)

    return 1 if any_failed else 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Sync curated skills from upstream repositories.")
    parser.add_argument("--target", choices=list(UPSTREAMS.keys()), help="Target specific upstream repository to sync.")
    parser.add_argument("--no-commit", action="store_true", help="Copy updated files but skip creating git commits.")
    args = parser.parse_args(argv)

    root = get_repo_root()
    return sync_all(root, target=args.target, no_commit=args.no_commit)


if __name__ == "__main__":
    sys.exit(main())
