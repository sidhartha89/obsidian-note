#!/usr/bin/env python3
import subprocess
import os
import sys
from config import REPO_PATH


def run(cmd):
    subprocess.run(cmd, check=True)

def main():
    if os.name != "nt":
        os.environ["SSH_AUTH_SOCK"] = f"/run/user/{os.getuid()}/ssh-agent.socket"

    if not os.path.isdir(REPO_PATH):
        print("❌ Vault not found")
        sys.exit(1)

    os.chdir(REPO_PATH)

    if not os.path.isdir(".git"):
        print("❌ Directory is not a git repository")
        sys.exit(1)

    try:
        run(["git", "pull", "--rebase", "--autostash"])
        print("⬇️ Vault updated successfully (pull on open)")
    except subprocess.CalledProcessError:
        print("⚠️ Pull failed — there may be a conflict that requires manual review")
        sys.exit(1)

if __name__ == "__main__":
    main()

