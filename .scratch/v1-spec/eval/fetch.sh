#!/usr/bin/env bash
# Fetches the evaluation vaults at pinned commits, Markdown files only.
# Usage: fetch.sh [dest]   (default: $XDG_CACHE_HOME/vault-search-eval)
set -euo pipefail
dest=${1:-${XDG_CACHE_HOME:-$HOME/.cache}/vault-search-eval}
mkdir -p "$dest"

# name  repo  commit  vault root inside the repo
vaults=(
  "de-wiki   data-engineering-community/data-engineering-wiki  db5b7a0cca95f3f5960aa0d7dfe0a3ba5e58c162  /"
  "blue-book lyz-code/blue-book                                e494de6c0d30b338b3117025819be35bdf1e5af6  /docs"
  "tldr      tldr-pages/tldr                                   875275a9402c0907a0d27380d6d363b651b82a00  /pages"
)

for row in "${vaults[@]}"; do
  read -r name repo commit root <<<"$row"
  dir="$dest/$name"
  if [[ "$(git -C "$dir" rev-parse HEAD 2>/dev/null)" == "$commit" ]]; then
    echo "$name: up to date"; continue
  fi
  rm -rf "$dir"
  git init -q "$dir"
  git -C "$dir" remote add origin "https://github.com/$repo.git"
  prefix=${root%/}
  git -C "$dir" sparse-checkout set --no-cone "$prefix/**/*.md" "$prefix/*.md" '!/.*/**'
  git -C "$dir" fetch -q --depth 1 --filter=blob:none origin "$commit"
  git -C "$dir" checkout -q FETCH_HEAD
  echo "$name: $(find "$dir$prefix" -name '*.md' -not -path '*/.*' | wc -l) notes at $dir$prefix"
done
