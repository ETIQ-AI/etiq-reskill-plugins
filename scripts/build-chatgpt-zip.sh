#!/usr/bin/env bash
# Build the ZIP that ChatGPT's plugin directory takes (platform.openai.com/plugins).
#
#   dist/<plugin>-chatgpt-directory.zip   plugin.json, mcp.json, LICENSE, skills/, assets/
#
# Only what OpenAI reads. Claude's manifests (.claude-plugin/, .mcp.json) and the README
# would only be noise in its review. Claude's directory needs no ZIP: it reads the plugin
# folder from this repository.
#
# Usage: scripts/build-chatgpt-zip.sh [plugin]   (default: etiq-reskilling)
set -euo pipefail

root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
plugin="${1:-etiq-reskilling}"
plugin_dir="$root/plugins/$plugin"
out="$root/dist/$plugin-chatgpt-directory.zip"

fail() { echo "build-chatgpt-zip: $*" >&2; exit 1; }

[[ -d "$plugin_dir" ]] || fail "no plugin at plugins/$plugin"
command -v zip >/dev/null || fail "zip is not installed"
python3 "$root/scripts/check.py" || fail "fix the errors above first"

mkdir -p "$root/dist"
rm -f "$out"
# -X drops extra file attributes, so rebuilding unchanged files gives the same contents.
(cd "$plugin_dir" && zip -qrX "$out" plugin.json mcp.json LICENSE skills assets -x '*.DS_Store')

echo "Built $out"
unzip -l "$out" | sed -n '4,$p' | head -n -2
