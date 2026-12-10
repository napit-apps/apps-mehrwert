#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"
if [[ $(git branch --show-current) != main || -n $(git status --porcelain) ]]; then
  echo "Bitte von einem sauberen, eingecheckten Stand auf main starten." >&2
  exit 1
fi

source_commit=$(git rev-parse --short HEAD)
tmp=$(mktemp -d)
# Resolve the path even when TMPDIR is relative.
tmp=$(cd "$tmp" && pwd -P)
target="$tmp/deployment"
cleanup() {
  if [[ -f "$target/.git" ]]; then
    git worktree remove --force "$target"
  fi
  rm -rf -- "$tmp"
}
trap cleanup EXIT

JEKYLL_ENV=production bundle exec jekyll build --config _config.yml --destination "$tmp/site"
test -s "$tmp/site/index.html"
test -s "$tmp/site/en/index.html"
cmp CNAME "$tmp/site/CNAME"
touch "$tmp/site/.nojekyll"

git fetch origin deployment
remote_commit=$(git rev-parse FETCH_HEAD)
git worktree add "$target" deployment
git -C "$target" merge --ff-only "$remote_commit"
rsync -a --delete --exclude='/.git' "$tmp/site/" "$target/"
git -C "$target" add -f -A
git -C "$target" diff --cached --stat

read -r -p "Stand $source_commit auf origin/deployment veröffentlichen? [ja/Nein] " answer
case "$answer" in
  ja|yes)
    if ! git -C "$target" diff --cached --quiet; then
      git -C "$target" commit -m "Publish site from $source_commit"
    fi
    git -C "$target" push origin HEAD:refs/heads/deployment
    ;;
  *) echo "Veröffentlichung abgebrochen." ;;
esac
