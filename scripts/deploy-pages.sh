#!/usr/bin/env bash
# Publish public/ to the `pages` branch, for the case where Forgejo Actions is
# not available (Codeberg's hosted runners are limited and may queue for hours).
#
# One-time setup, in the repository settings on Codeberg:
#   Settings -> Webhooks -> Add webhook -> type `git-pages`
#   Target URL: https://yushi_61.codeberg.page/yushi.sh/
#   Branch filter: pages
#
# After that, this script is an alternative to the CI deploy step:
#   scripts/deploy-pages.sh
set -euo pipefail

branch=pages
root=$(git rev-parse --show-toplevel)
cd "$root"

if ! git diff --quiet || ! git diff --cached --quiet; then
    echo "deploy-pages: working tree is dirty, commit or stash first" >&2
    exit 1
fi

uv run python build.py >/dev/null
test -f public/index.html || { echo "deploy-pages: build produced nothing" >&2; exit 1; }

# a previous run that died leaves the branch registered to a temp path
git worktree prune

tmp=$(mktemp -d)
trap 'git worktree remove --force "$tmp" >/dev/null 2>&1 || true; rm -rf "$tmp"' EXIT

if git show-ref --verify --quiet "refs/heads/$branch"; then
    git worktree add --quiet "$tmp" "$branch"
else
    git worktree add --quiet --detach "$tmp"
    git -C "$tmp" checkout --quiet --orphan "$branch"
    git -C "$tmp" rm -rq --cached . 2>/dev/null || true
    find "$tmp" -mindepth 1 -maxdepth 1 -not -name .git -exec rm -rf {} +
fi

# mirror the build output, including deletions. --exclude=.git matters: in a
# linked worktree .git is a file, and rsync would otherwise delete it.
rsync -a --delete --exclude=.git public/ "$tmp"/

git -C "$tmp" add -A
if git -C "$tmp" diff --cached --quiet; then
    echo "deploy-pages: nothing changed since the last deploy"
    exit 0
fi

git -C "$tmp" commit --quiet -m "deploy: $(date -u +%Y-%m-%dT%H:%M:%SZ)"
git -C "$tmp" push --force origin "$branch"
echo "deploy-pages: pushed $branch; Codeberg Pages will publish on the webhook"
