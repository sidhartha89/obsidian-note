#!/usr/bin/env python3
import subprocess
import os
import sys
from datetime import datetime

from config import REPO_PATH

def run(cmd):
    subprocess.run(cmd, check=True)

def has_changes():
    result = subprocess.run(
        ["git", "status", "--porcelain"],
        stdout=subprocess.PIPE,
        text=True
    )
    return bool(result.stdout.strip())

def main():
    if os.name != "nt":
        os.environ["SSH_AUTH_SOCK"] = f"/run/user/{os.getuid()}/ssh-agent.socket"

    if not os.path.isdir(REPO_PATH):
        print("❌ Vault not found")
        sys.exit(1)

    os.chdir(REPO_PATH)

    if not has_changes():
        print("ℹ️ No local changes to push")
        sys.exit(0)

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    commit_msg = f"obsidian sync: {timestamp}"

    try:
        run(["git", "add", "."])
        run(["git", "commit", "-m", commit_msg])
        run(["git", "push"])
        print("🚀 Vault pushed successfully (push on close)")
    except subprocess.CalledProcessError:
        print("⚠️ Push failed — run pull before trying again")
        sys.exit(1)

if __name__ == "__main__":
    main()

