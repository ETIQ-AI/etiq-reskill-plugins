#!/usr/bin/env python3
"""Check every plugin in this repo against what Claude's and ChatGPT's directories check.

Run it before pushing: python3 scripts/check.py

It covers the structural rules the directories' automated checks apply, so a mistake shows
up here rather than in a portal. It doesn't replace them: run `claude plugin validate
plugins/<name>` and the developer portal's Validate as well (SUBMITTING.md). Standard library
only, so it runs anywhere Python 3.9+ does.
"""

import json
import re
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGINS = ROOT / "plugins"

# Claude's plugin pre-submission checklist.
JUNK = {".DS_Store", "Thumbs.db", "desktop.ini", "__MACOSX"}
IMAGE_SUFFIXES = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg"}
MAX_TEXT_BYTES = 256 * 1024
MIN_README_WORDS = 40
# OpenAI's submission requirements.
POSITIVE_CASES, NEGATIVE_CASES = 5, 3
MAX_DEFAULT_PROMPTS = 3
MIN_ICON_PX, MAX_ICON_PX = 48, 4096

errors: list[str] = []
warnings: list[str] = []


def error(where: Path, message: str) -> None:
    errors.append(f"{where.relative_to(ROOT)}: {message}")


def warn(where: Path, message: str) -> None:
    warnings.append(f"{where.relative_to(ROOT)}: {message}")


def load_json(path: Path):
    if not path.is_file():
        error(path, "missing")
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except ValueError as exc:
        error(path, f"not valid JSON ({exc})")
        return None


def png_size(path: Path) -> tuple[int, int] | None:
    with path.open("rb") as f:
        header = f.read(24)
    if header[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    return struct.unpack(">II", header[16:24])


def readme_words(path: Path) -> int:
    # Words inside code blocks don't count towards Claude's 40.
    text = re.sub(r"```.*?```", "", path.read_text(encoding="utf-8"), flags=re.S)
    return len(text.split())


def check_skill(skill_md: Path) -> None:
    text = skill_md.read_text(encoding="utf-8")
    match = re.match(r"---\n(.*?)\n---\n", text, flags=re.S)
    if not match:
        error(skill_md, "must start with a --- frontmatter block")
        return
    fields = dict(re.findall(r"^(\w+): *(.*)$", match.group(1), flags=re.M))
    folder = skill_md.parent.name
    if fields.get("name") != folder:
        error(skill_md, f"frontmatter name {fields.get('name')!r} must match its folder {folder!r}")
    if not re.fullmatch(r"[a-z0-9-]{1,64}", fields.get("name", "")):
        error(skill_md, "name must be lowercase letters, digits and hyphens, at most 64")
    description = fields.get("description", "")
    if not description:
        error(skill_md, "frontmatter needs a one-line description")
    elif len(description) > 1024:
        error(skill_md, f"description is {len(description)} characters, the limit is 1024")


def check_asset(plugin: Path, manifest: Path, reference: str) -> None:
    if not reference.startswith("./"):
        error(manifest, f"asset path {reference!r} must start with ./")
        return
    asset = (plugin / reference).resolve()
    if plugin.resolve() not in asset.parents or not asset.is_file():
        error(manifest, f"asset {reference!r} is missing or outside the plugin")
        return
    if asset.suffix.lower() == ".png":
        size = png_size(asset)
        if size is None:
            error(manifest, f"{reference} is not a PNG")
        elif size[0] != size[1] or not MIN_ICON_PX <= size[0] <= MAX_ICON_PX:
            error(manifest, f"{reference} must be square, {MIN_ICON_PX}-{MAX_ICON_PX}px; it is {size[0]}x{size[1]}")


def check_files(plugin: Path) -> None:
    for path in plugin.rglob("*"):
        if path.name in JUNK:
            error(path, "operating system file; Claude's directory blocks the plugin")
        elif path.is_symlink():
            error(path, "symbolic link; commit a regular file")
        elif path.is_file() and path.suffix.lower() not in IMAGE_SUFFIXES:
            if path.stat().st_size > MAX_TEXT_BYTES:
                warn(path, "over 256 KiB; Claude's directory holds it for a reviewer")


def check_claude(plugin: Path) -> dict | None:
    manifest_path = plugin / ".claude-plugin" / "plugin.json"
    manifest = load_json(manifest_path)
    if manifest is None:
        return None
    if manifest.get("name") != plugin.name:
        error(manifest_path, f"name {manifest.get('name')!r} must match the folder {plugin.name!r}")
    for field in ("description", "author", "version"):
        if not manifest.get(field):
            warn(manifest_path, f"no {field}")
    for field in ("homepage", "repository", "documentationUrl", "supportUrl", "privacyPolicyUrl", "termsOfServiceUrl"):
        value = manifest.get(field, "")
        if not value.startswith("https://"):
            error(manifest_path, f"{field} must be an https:// URL")
    if manifest.get("icon"):
        check_asset(plugin, manifest_path, manifest["icon"])

    servers_path = plugin / ".mcp.json"
    servers = load_json(servers_path)
    for name, server in ((servers or {}).get("mcpServers") or {}).items():
        if server.get("type") != "http" or not str(server.get("url", "")).startswith("https://"):
            error(servers_path, f"server {name!r} must be type http with an https:// url")
    return manifest


def check_chatgpt(plugin: Path) -> dict | None:
    manifest_path = plugin / "plugin.json"
    manifest = load_json(manifest_path)
    if manifest is None:
        return None
    if manifest.get("name") != plugin.name:
        error(manifest_path, f"name {manifest.get('name')!r} must match the folder {plugin.name!r}")
    openai = (manifest.get("extensions") or {}).get("com.openai") or {}
    interface = openai.get("interface") or {}
    for field in ("websiteURL", "supportURL", "privacyPolicyURL", "termsOfServiceURL"):
        if not str(interface.get(field, "")).startswith("https://"):
            error(manifest_path, f"interface.{field} must be an https:// URL")
    if len(interface.get("displayName", "")) > 30:
        error(manifest_path, "interface.displayName is over 30 characters")
    if len(interface.get("defaultPrompt") or []) > MAX_DEFAULT_PROMPTS:
        error(manifest_path, f"interface.defaultPrompt has more than {MAX_DEFAULT_PROMPTS} prompts")
    for field in ("logo", "composerIcon"):
        if interface.get(field):
            check_asset(plugin, manifest_path, interface[field])
        else:
            error(manifest_path, f"interface.{field} is required")
    cases = (openai.get("review") or {}).get("test_cases") or {}
    if len(cases.get("positive") or []) != POSITIVE_CASES or len(cases.get("negative") or []) != NEGATIVE_CASES:
        warn(manifest_path, f"submission needs exactly {POSITIVE_CASES} positive and {NEGATIVE_CASES} negative test cases")
    if not (openai.get("review") or {}).get("demo_recording_url"):
        warn(manifest_path, "review.demo_recording_url is required before submitting")

    servers_path = plugin / "mcp.json"
    servers = load_json(servers_path)
    for name, server in ((servers or {}).get("mcpServers") or {}).items():
        if not str(server.get("url", "")).startswith("https://"):
            error(servers_path, f"server {name!r} needs an https:// url")
        auth = ((server.get("extensions") or {}).get("com.openai") or {}).get("auth") or {}
        if auth.get("type") in ("oauth", "mixed"):
            for field in ("authorizationUrl", "tokenUrl"):
                if not str(auth.get(field, "")).startswith("https://"):
                    error(servers_path, f"server {name!r}: auth.{field} must be an https:// URL")
            mode = (auth.get("client") or {}).get("mode")
            if mode == "dcr" and not auth.get("registrationUrl"):
                error(servers_path, f"server {name!r}: dcr needs auth.registrationUrl")
            if mode == "cimd" and set(auth.get("client") or {}) != {"mode"}:
                error(servers_path, f"server {name!r}: for cimd, client holds only mode")
    return manifest


def check_plugin(plugin: Path) -> None:
    readme = plugin / "README.md"
    if not readme.is_file():
        error(readme, "missing")
    elif readme_words(readme) < MIN_README_WORDS:
        error(readme, f"needs at least {MIN_README_WORDS} words outside code blocks")

    licence = plugin / "LICENSE"
    if not licence.is_file():
        error(licence, "missing; Claude's directory blocks a plugin without one")
    elif (ROOT / "LICENSE").is_file() and licence.read_bytes() != (ROOT / "LICENSE").read_bytes():
        error(licence, "differs from the repository's LICENSE; keep the two copies identical")

    skills = sorted(plugin.glob("skills/*/SKILL.md"))
    if not skills:
        error(plugin, "no skills/*/SKILL.md")
    for skill_md in skills:
        check_skill(skill_md)

    check_files(plugin)
    claude, chatgpt = check_claude(plugin), check_chatgpt(plugin)
    if claude and chatgpt and claude.get("version") != chatgpt.get("version"):
        error(plugin, "the two plugin.json files disagree on version; raise both together")


def check_marketplace(plugins: list[Path]) -> None:
    path = ROOT / ".claude-plugin" / "marketplace.json"
    marketplace = load_json(path)
    if marketplace is None:
        return
    listed = set()
    for entry in marketplace.get("plugins") or []:
        source = entry.get("source", "")
        target = (ROOT / source).resolve() if isinstance(source, str) else None
        if target is None or not target.is_dir():
            error(path, f"entry {entry.get('name')!r} points at {source!r}, which isn't a folder here")
            continue
        listed.add(target)
        if entry.get("name") != target.name:
            error(path, f"entry {entry.get('name')!r} must be named after its folder {target.name!r}")
    for plugin in plugins:
        if plugin.resolve() not in listed:
            error(path, f"{plugin.name} is not listed")


def main() -> int:
    plugins = sorted(p for p in PLUGINS.iterdir() if p.is_dir())
    for plugin in plugins:
        check_plugin(plugin)
    check_marketplace(plugins)
    for message in warnings:
        print(f"warning: {message}")
    for message in errors:
        print(f"error: {message}")
    if errors:
        return 1
    print(f"Checked {len(plugins)} plugin(s): no errors.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
