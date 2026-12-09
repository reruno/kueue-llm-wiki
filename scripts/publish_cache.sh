#!/usr/bin/env bash
# Publish the JSON cache of scripts/collect_gh.py as a GitHub release.
#
# `collect_gh.py seed` (and `backfill`, which runs `seed` first) downloads the
# newest release with a "cache-" tag, so that nobody has to fetch all issues
# and PRs again.
#
# CAUTION: this script makes a public release. Run it by hand only.
#
# Usage:
#   scripts/publish_cache.sh
#   CACHE_RELEASE_REPO=owner/name scripts/publish_cache.sh

set -euo pipefail

cd "$(dirname "${BASH_SOURCE[0]}")/.."

REPO="${REPO:-kubernetes-sigs/kueue}"
SLUG="${REPO/\//__}"
RELEASE_REPO="${CACHE_RELEASE_REPO:-reruno/kueue-llm-wiki}"
DAY="$(date -u +%Y-%m-%d)"
TAG="cache-${DAY}"
DIR=".cache/github/release"

REPO="$REPO" python3 scripts/collect_gh.py pack

echo "==> Creating release ${TAG} in ${RELEASE_REPO}..."
# --latest=false: a cache release must not hide the normal "latest" release.
gh release create "$TAG" \
    --repo "$RELEASE_REPO" \
    --title "GitHub data cache ${DAY}" \
    --latest=false \
    --notes "JSON cache of the issues and pull requests of ${REPO}, made by scripts/collect_gh.py.
Run \`python3 scripts/collect_gh.py seed\` to use it. The content is third-party GitHub content; see README.md." \
    "${DIR}/manifest-${SLUG}.json" "${DIR}/cache-${SLUG}.tar"
