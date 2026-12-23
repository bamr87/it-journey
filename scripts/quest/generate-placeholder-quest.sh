#!/usr/bin/env bash
# Create a new draft quest from the canonical template.
#
# Usage: ./scripts/quest/generate-placeholder-quest.sh <level> <quest-slug> "<quest-title>" [options]
#
# This is a wrapper around scaffold_quest.py, which checks every value against
# quest_registry.py before it writes anything. Run it with --help for the options.
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
exec python3 "${SCRIPT_DIR}/scaffold_quest.py" "$@"
