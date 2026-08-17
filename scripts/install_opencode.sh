#!/usr/bin/env bash
# install_opencode.sh — install fusion_skills into an opencode skills directory.
#
# opencode discovers skills as <skills-dir>/<name>/SKILL.md with `name` and
# `description` frontmatter. fusion_skills already follows that format, so
# installation means copying (or symlinking) the skill directories while
# preserving the full structure — including the sibling `fusion-shared`
# support package that other skills load via `../fusion-shared/...` paths.
#
# Usage:
#   scripts/install_opencode.sh                 # install all skills globally (copy)
#   scripts/install_opencode.sh --list          # list available skills
#   scripts/install_opencode.sh --skill fusion-data-analysis --skill fusion-diagnostics
#   scripts/install_opencode.sh --project /path/to/repo    # project-level (.opencode/skills)
#   scripts/install_opencode.sh --dir /custom/skills       # explicit target dir
#   scripts/install_opencode.sh --symlink                   # link instead of copy
#   scripts/install_opencode.sh --dry-run                   # preview without changes
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SKILLS_SRC="$REPO_DIR/skills"
SHARED_NAME="fusion-shared"

MODE="copy"
TARGET=""
DRY_RUN=0
SELECTED=()

usage() {
    sed -n '2,16p' "${BASH_SOURCE[0]}" | sed 's/^# \{0,1\}//'
    exit "${1:-0}"
}

# ---- argument parsing -----------------------------------------------------
while [[ $# -gt 0 ]]; do
    case "$1" in
        --list)
            echo "Available fusion skills (fusion-shared is a support package, auto-installed):"
            for d in "$SKILLS_SRC"/*/; do
                name="$(basename "$d")"
                [[ "$name" == "$SHARED_NAME" ]] && continue
                desc=""
                [[ -f "$d/SKILL.md" ]] && desc="$(awk '/^description:/{f=1;next} f&&/^[a-z_]+:/{exit} f{printf "%s",substr($0,1,80)}' "$d/SKILL.md" | head -c 80)"
                printf '  %-28s %s\n' "$name" "$desc"
            done
            exit 0
            ;;
        --global)
            TARGET="${XDG_CONFIG_HOME:-$HOME/.config}/opencode/skills"
            ;;
        --project)
            [[ $# -lt 2 ]] && { echo "error: --project needs a directory" >&2; exit 2; }
            TARGET="$2/.opencode/skills"
            shift
            ;;
        --dir)
            [[ $# -lt 2 ]] && { echo "error: --dir needs a path" >&2; exit 2; }
            TARGET="$2"
            shift
            ;;
        --skill)
            [[ $# -lt 2 ]] && { echo "error: --skill needs a name" >&2; exit 2; }
            SELECTED+=("$2")
            shift
            ;;
        --copy)   MODE="copy" ;;
        --symlink) MODE="symlink" ;;
        --dry-run) DRY_RUN=1 ;;
        -h|--help) usage 0 ;;
        *) echo "error: unknown option: $1" >&2; usage 2 ;;
    esac
    shift
done

if [[ -z "$TARGET" ]]; then
    TARGET="${XDG_CONFIG_HOME:-$HOME/.config}/opencode/skills"
fi

# ---- select skills ---------------------------------------------------------
if [[ ${#SELECTED[@]} -eq 0 ]]; then
    for d in "$SKILLS_SRC"/*/; do
        name="$(basename "$d")"
        [[ "$name" == "$SHARED_NAME" ]] && continue
        SELECTED+=("$name")
    done
fi

# fusion-shared is always installed as a sibling so ../fusion-shared paths resolve.
SELECTED+=("$SHARED_NAME")

# ---- helpers ----------------------------------------------------------------
skill_exists() { [[ -d "$SKILLS_SRC/$1" && -f "$SKILLS_SRC/$1/SKILL.md" ]]; }

frontmatter_name() {
    awk '/^---$/{n++;next} n==1 && /^name:/{gsub(/^name:[ \t]*/,"");print;exit}' "$1" | tr -d '"'"'"
}

install_skill() {
    local name="$1" src="$SKILLS_SRC/$1" dst="$TARGET/$1"
    if ! skill_exists "$name"; then
        echo "  [SKIP] $name — not found in $SKILLS_SRC"
        return 0
    fi
    local fm
    fm="$(frontmatter_name "$src/SKILL.md")"
    if [[ "$fm" != "$name" ]]; then
        echo "  [WARN] $name — SKILL.md frontmatter name '$fm' != dir name '$name'; opencode may not discover it"
    fi
    if [[ $DRY_RUN -eq 1 ]]; then
        echo "  [DRY]  $name ($MODE) -> $dst"
        return 0
    fi
    mkdir -p "$TARGET"
    rm -rf "$dst"
    if [[ "$MODE" == "symlink" ]]; then
        ln -s "$src" "$dst"
        echo "  [LINK] $name -> $dst"
    else
        cp -R "$src" "$dst"
        echo "  [COPY] $name -> $dst"
    fi
}

# ---- main -------------------------------------------------------------------
echo "# installing fusion_skills for opencode"
echo "#   source: $SKILLS_SRC"
echo "#   target: $TARGET  (mode: $MODE)$([ $DRY_RUN -eq 1 ] && echo ', DRY-RUN')"

for name in "${SELECTED[@]}"; do
    install_skill "$name"
done

if [[ $DRY_RUN -eq 0 ]]; then
    echo
    echo "# done. Notes:"
    echo "#   - restart opencode (or start a new session) so skills are discovered"
    echo "#   - fusion-shared is a support package: it appears in the skill list but is"
    echo "#     loaded by other fusion-* skills, not invoked standalone"
    echo "#   - update later with: git -C '$REPO_DIR' pull && $0"
else
    echo
    echo "# dry-run finished — rerun without --dry-run to apply"
fi
