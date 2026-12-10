#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"
if [[ $(git branch --show-current) != main || -n $(git status --porcelain) ]]; then
  echo "Bitte von einem sauberen, eingecheckten Stand auf main starten." >&2
  exit 1
fi

source_commit=$(git rev-parse --short HEAD)
build=$(mktemp -d)
trap 'rm -rf -- "$build"' EXIT
JEKYLL_ENV=production bundle exec jekyll build --config _config.yml --destination "$build"
test -s "$build/index.html" && test -s "$build/en/index.html" || exit 1
cmp CNAME "$build/CNAME"
touch "$build/.nojekyll"

read -r -p "Stand $source_commit veröffentlichen? [ja/Nein] " answer
[[ "$answer" == ja || "$answer" == yes ]] || exit 0

# Read this block before switching: deployment does not contain this script.
{
  git switch --no-overwrite-ignore deployment
  trap 'git switch --no-overwrite-ignore main; rm -rf -- "$build"' EXIT
  git pull --ff-only origin deployment
  git rm -rq --ignore-unmatch -- .
  cp -R "$build/." .
  # Stage exactly the build, excluding local folders such as docs/ or vendor/.
  git --work-tree="$build" add -f -A
  if ! git diff --cached --quiet; then
    git commit -m "Publish site from $source_commit"
  fi
  git push origin deployment
}
