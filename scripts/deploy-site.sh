#!/usr/bin/env bash
# Publish site/ (the app's home page, privacy policy and terms, and the sample
# project's pages from scripts/site-samples.py) to the
# Esoterics611/Esoterics611.github.io repo, which GitHub Pages serves at
# https://esoterics611.github.io/ (the domain Google's consent screen verifies).
# A cloud session needs that repo attached first (add_repo, push access).
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
DEST="${1:-$(dirname "$PWD")/esoterics611.github.io}"
[ -d "$DEST/.git" ] || git clone --depth 1 https://github.com/Esoterics611/esoterics611.github.io "$DEST"
git -C "$DEST" pull -q --ff-only
# What is live may have been published from another branch: publishing from a copy that does not hold it would take
# it off the site (2026-12-24: a booklet live from one branch, unknown to main). So the last commit published must be
# in this branch's history; if it is not, merge its branch first.
git -C "$DEST" fetch -q --depth 60 origin || true
LAST="$(git -C "$DEST" log --grep='^Site from sefer-forge ' -1 --format=%s | awk '{print $NF}')"
if [ -n "$LAST" ]; then
  git cat-file -e "$LAST^{commit}" 2>/dev/null || git fetch -q origin
  if ! git merge-base --is-ancestor "$LAST" HEAD 2>/dev/null; then
    echo "site: NOT published. The live site was published from $LAST, which this branch does not contain:" >&2
    git branch -r --contains "$LAST" 2>/dev/null | sed 's/^/  on /' >&2 || true
    echo "Merge that branch, rebuild the catalog (python scripts/build-catalog.py), then publish." >&2
    exit 1
  fi
fi
if [ -n "$(git status --porcelain -- site)" ]; then echo "site: NOT published. site/ has changes not committed: commit them first." >&2; exit 1; fi
cp -r site/. "$DEST"/
git -C "$DEST" add -A
if git -C "$DEST" diff --cached --quiet; then echo "site: nothing changed"; exit 0; fi
git -C "$DEST" -c user.email=192616319+Esoterics611@users.noreply.github.com -c user.name="Ronnie Rendel" \
    commit -qm "Site from sefer-forge $(git rev-parse --short HEAD)"
git -C "$DEST" push -q origin HEAD
echo "site: published to https://esoterics611.github.io/"
