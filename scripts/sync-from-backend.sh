#!/usr/bin/env bash
# Sync skills from backend development directory to genieus-skills repo.
#
# Backend is the source of truth for skill content (SKILL.md body, technical
# frontmatter, supporting files). This repo adds display frontmatter (slug,
# tagline, stats, faq, install) for the website skill pages.
#
# The script copies skill directories and merges SKILL.md frontmatter:
#   - Technical fields (name, description, user-invocable, allowed-tools) ← backend
#   - Display fields (slug, tagline, category, icon, keywords, stats, faq, install) ← preserved
#
# Usage:
#   ./scripts/sync-from-backend.sh                    # sync all shared skills
#   ./scripts/sync-from-backend.sh generate-image     # sync one skill
#   ./scripts/sync-from-backend.sh --dry-run           # preview without writing
#   ./scripts/sync-from-backend.sh --add tiktok-hook-generator  # publish a new skill

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
SKILLS_DIR="$REPO_ROOT/skills"

# Backend skills location — adjust if your layout differs
BACKEND_SKILLS="${BACKEND_SKILLS_DIR:-/Users/hungquocto/Research/appmail/application/backend/src/appmail_backend/services/sandbox/skills}"

DRY_RUN=false
ADD_MODE=false
TARGETS=()

# Parse args
while [[ $# -gt 0 ]]; do
  case "$1" in
    --dry-run) DRY_RUN=true; shift ;;
    --add)     ADD_MODE=true; shift ;;
    *)         TARGETS+=("$1"); shift ;;
  esac
done

# If no targets, sync all skills that already exist in genieus-skills
if [[ ${#TARGETS[@]} -eq 0 && "$ADD_MODE" == false ]]; then
  for dir in "$SKILLS_DIR"/*/; do
    [[ -d "$dir" ]] && TARGETS+=("$(basename "$dir")")
  done
fi

if [[ ${#TARGETS[@]} -eq 0 ]]; then
  echo "No skills to sync. Use --add <skill-name> to publish a new skill."
  exit 0
fi

echo "Backend:  $BACKEND_SKILLS"
echo "Public:   $SKILLS_DIR"
echo "Mode:     $(if $DRY_RUN; then echo 'dry-run'; else echo 'live'; fi)"
echo "Skills:   ${TARGETS[*]}"
echo ""

sync_skill() {
  local name="$1"
  local src="$BACKEND_SKILLS/$name"
  local dst="$SKILLS_DIR/$name"

  if [[ ! -d "$src" ]]; then
    echo "  SKIP  $name — not found in backend"
    return
  fi

  # Check if this is a new skill being added
  local is_new=false
  [[ ! -d "$dst" ]] && is_new=true

  if $is_new && ! $ADD_MODE; then
    echo "  SKIP  $name — not in public repo (use --add to publish)"
    return
  fi

  # Save existing display frontmatter before overwriting
  local display_fields=""
  if [[ -f "$dst/SKILL.md" ]]; then
    display_fields=$(python3 "$SCRIPT_DIR/merge-frontmatter.py" extract "$dst/SKILL.md" 2>/dev/null || true)
  fi

  if $DRY_RUN; then
    if $is_new; then
      echo "  ADD   $name (new skill)"
    else
      # Show what would change
      local changes
      changes=$(diff -rq "$dst" "$src" --exclude="*.zip" --exclude=".DS_Store" 2>/dev/null || true)
      if [[ -z "$changes" && -z "$display_fields" ]]; then
        echo "  OK    $name (no changes)"
      else
        echo "  SYNC  $name"
        [[ -n "$changes" ]] && echo "$changes" | sed 's/^/        /'
      fi
    fi
    return
  fi

  # Copy all files except .zip and .DS_Store
  mkdir -p "$dst"
  rsync -a --delete \
    --exclude="*.zip" \
    --exclude=".DS_Store" \
    "$src/" "$dst/"

  # Re-apply display frontmatter
  if [[ -n "$display_fields" ]]; then
    python3 "$SCRIPT_DIR/merge-frontmatter.py" merge "$dst/SKILL.md" "$display_fields"
  fi

  # Append platform CTA section (auto-generated, contextual per skill)
  python3 "$SCRIPT_DIR/merge-frontmatter.py" append-cta "$dst/SKILL.md" "$name"

  if $is_new; then
    echo "  ADD   $name ✓"
    echo "        → Add display frontmatter: slug, tagline, category, icon, keywords, stats, faq, install"
  else
    echo "  SYNC  $name ✓"
  fi
}

for skill in "${TARGETS[@]}"; do
  sync_skill "$skill"
done

echo ""
echo "Done. Review changes with: git diff"
