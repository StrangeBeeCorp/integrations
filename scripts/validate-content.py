#!/usr/bin/env python3
"""Safety and link checks on the repository content and the generated catalogs.

Fails the build on content that should not be published, and reports links that lead nowhere.

Usage:
    python scripts/validate-content.py            # offline checks, exit 1 on any error
    python scripts/validate-content.py --online   # also request every external link (warnings only)

Errors (exit 1):
  - a symbolic link anywhere in the repository
  - an SVG that can run code or load something external
  - active content (script, event handler, javascript: url) in a text of the generated catalogs
  - a link of the generated catalogs to a file of this repository that does not exist
  - a declared url that is not a plain http(s) url, or that carries credentials
  - a workflow export that carries a credential, an organisation id or a personal email address

Warnings (never fail the build):
  - a url with characters that must be percent-encoded, an http:// url
  - an external link that does not answer (--online only)
"""

import argparse
import json
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Dict, Iterator, List, Optional, Tuple
from urllib.parse import unquote, urlsplit
import urllib.error
import urllib.request

import yaml

sys.path.insert(0, str(Path(__file__).parent))
from manifest_utils import BASE_URL, GITHUB_BASE_URL  # noqa: E402

GENERATED_DIR = Path('.generated')
CONTENT_DIRS = (Path('integrations'), Path('.upstream'), GENERATED_DIR)
SKIPPED_DIRS = {'.git', '__pycache__', 'node_modules'}

errors: List[str] = []
warnings: List[str] = []


def error(message: str) -> None:
    errors.append(message)


def warning(message: str) -> None:
    warnings.append(message)


def tracked_or_all_files(roots) -> Iterator[Path]:
    """Files under the given folders, symbolic links included and not followed."""
    for root in roots:
        if not root.exists():
            continue
        for path in sorted(root.rglob('*')):
            if SKIPPED_DIRS.intersection(path.parts):
                continue
            if path.is_symlink() or path.is_file():
                yield path


# --------------------------------------------------------------------------------------------
# Symbolic links
# --------------------------------------------------------------------------------------------

def check_symlinks() -> None:
    """Only regular files are expected in the repository."""
    for path in tracked_or_all_files(CONTENT_DIRS + (Path('scripts'), Path('.github'))):
        if path.is_symlink():
            error(f"{path}: symbolic links are not allowed")


# --------------------------------------------------------------------------------------------
# SVG files
# --------------------------------------------------------------------------------------------

SVG_FORBIDDEN = (
    (re.compile(r'<\s*script\b', re.I), 'a <script> element'),
    (re.compile(r'<\s*foreignObject\b', re.I), 'a <foreignObject> element'),
    (re.compile(r'<\s*(iframe|embed|object)\b', re.I), 'an embedded document'),
    (re.compile(r'\son[a-z]+\s*=', re.I), 'an event handler attribute'),
    (re.compile(r'javascript\s*:', re.I), 'a javascript: url'),
    (re.compile(r'<!ENTITY', re.I), 'an XML entity declaration'),
    # A reference may only target the file itself (#id) or inline data
    (re.compile(r'(?:xlink:)?href\s*=\s*["\']\s*(?!#|data:image/)[^"\']', re.I), 'a link to an external resource'),
    (re.compile(r'url\(\s*["\']?\s*(?!#|data:image/)[a-z][a-z0-9+.-]*:', re.I), 'a url() to an external resource'),
    (re.compile(r'@import\b', re.I), 'a CSS @import'),
)


def check_svg_files() -> None:
    for path in tracked_or_all_files((Path('integrations'),)):
        if path.suffix.lower() != '.svg' or path.is_symlink():
            continue
        try:
            content = path.read_text(encoding='utf-8', errors='replace')
        except OSError as e:
            error(f"{path}: cannot be read ({e})")
            continue
        for pattern, label in SVG_FORBIDDEN:
            if pattern.search(content):
                error(f"{path}: contains {label}")


# --------------------------------------------------------------------------------------------
# Generated catalogs: texts and links
# --------------------------------------------------------------------------------------------

ACTIVE_CONTENT = (
    (re.compile(r'<\s*script\b', re.I), '<script>'),
    (re.compile(r'<\s*(iframe|embed|object|svg|img|link|meta|style|form)\b', re.I), 'an HTML element'),
    (re.compile(r'\bon(error|load|click|mouseover|focus)\s*=', re.I), 'an event handler'),
    (re.compile(r'javascript\s*:', re.I), 'a javascript: url'),
    (re.compile(r'data\s*:\s*text/html', re.I), 'a data:text/html url'),
)

# What a url must not contain once written in a catalog: it has to be percent-encoded
UNSAFE_URL_CHARACTERS = re.compile(r'[\s<>"{}|\\^`]')
# Hosts used in examples and placeholders: never requested, never reported
PLACEHOLDER_HOSTS = re.compile(r'(^|\.)(example\.(com|org|net)|localhost|.*\.local|your-domain\.[a-z.]+)$', re.I)


def walk_strings(value, path: str = '') -> Iterator[Tuple[str, str]]:
    if isinstance(value, dict):
        for key, child in value.items():
            yield from walk_strings(child, f"{path}.{key}" if path else str(key))
    elif isinstance(value, list):
        for index, child in enumerate(value):
            yield from walk_strings(child, f"{path}[{index}]")
    elif isinstance(value, str):
        yield path, value


def check_url_shape(url: str, where: str) -> Optional[str]:
    """Report what is wrong with a url. Returns the url when it is an external http(s) one."""
    try:
        parts = urlsplit(url)
    except ValueError:
        error(f"{where}: not a valid url: {url[:120]}")
        return None
    if parts.scheme not in ('http', 'https') or not parts.hostname:
        error(f"{where}: not an http(s) url: {url[:120]}")
        return None
    if parts.username or parts.password:
        error(f"{where}: url carries credentials: {parts.scheme}://…@{parts.hostname}")
        return None
    if UNSAFE_URL_CHARACTERS.search(url):
        warning(f"{where}: url is not percent-encoded: {url[:160]}")
    if parts.scheme == 'http' and not PLACEHOLDER_HOSTS.search(parts.hostname):
        warning(f"{where}: http:// url, https:// expected: {url[:160]}")
    return url


def check_generated_catalogs(external_urls: Dict[str, str]) -> None:
    """Every text of the generated JSON catalogs: no active content, no link to a missing file."""
    if not GENERATED_DIR.exists():
        error(f"{GENERATED_DIR} not found: run scripts/generate-catalogs.py first")
        return
    missing_files: Dict[str, str] = {}
    for path in sorted(GENERATED_DIR.rglob('*.json')):
        try:
            data = json.loads(path.read_text(encoding='utf-8'))
        except (OSError, ValueError) as e:
            error(f"{path}: invalid JSON ({e})")
            continue
        for field, text in walk_strings(data):
            where = f"{path} › {field}"
            for pattern, label in ACTIVE_CONTENT:
                if pattern.search(text):
                    error(f"{where}: contains {label}: {text[:100]!r}")
            # Only values that are a url as a whole. A link to this repository can hold spaces
            # (folder names), any other text with a space is prose that starts with a url.
            if not re.match(r'https?://\S', text):
                continue
            if ' ' in text.strip() and not text.startswith((BASE_URL, GITHUB_BASE_URL)):
                continue
            # A link to a file of this repository must lead to a file that exists
            local = None
            for base in (BASE_URL, GITHUB_BASE_URL):
                if text.startswith(base + '/'):
                    local = unquote(re.split(r'[?#]', text[len(base) + 1:], maxsplit=1)[0])
            if local is not None:
                if UNSAFE_URL_CHARACTERS.search(text):
                    warning(f"{where}: url is not percent-encoded: {text[:160]}")
                target = Path(local)
                if '..' in target.parts or not target.exists():
                    missing_files.setdefault(local, f"{path} › {field}")
                continue
            if check_url_shape(text, where):
                external_urls.setdefault(text, where)
    for missing in sorted(missing_files):
        error(f"link to a file that does not exist: {missing}  (first seen in {missing_files[missing]})")
    for path in sorted(list(GENERATED_DIR.rglob('*.yml')) + list(GENERATED_DIR.rglob('*.yaml'))):
        try:
            yaml.safe_load(path.read_text(encoding='utf-8'))
        except (OSError, yaml.YAMLError) as e:
            error(f"{path}: invalid YAML ({e})")


# --------------------------------------------------------------------------------------------
# Declared urls (vendor.yml and the generic workflows metadata)
# --------------------------------------------------------------------------------------------

URL_KEYS = {'url', 'homepage', 'documentation', 'documentationUrl', 'link', 'icon'}


def check_declared_urls(external_urls: Dict[str, str]) -> None:
    files = sorted(Path('integrations/vendors').glob('*/vendor.yml'))
    files.append(Path('integrations/generic/thehive/workflows/_metadata.yml'))
    for path in files:
        if not path.exists():
            continue
        try:
            data = yaml.safe_load(path.read_text(encoding='utf-8'))
        except (OSError, yaml.YAMLError) as e:
            error(f"{path}: invalid YAML ({e})")
            continue
        for field, text in walk_strings(data):
            if field.rsplit('.', 1)[-1] in URL_KEYS and text.strip():
                if check_url_shape(text, f"{path} › {field}"):
                    external_urls.setdefault(text, f"{path} › {field}")


# --------------------------------------------------------------------------------------------
# Workflow exports
# --------------------------------------------------------------------------------------------

CREDENTIAL_KEY = re.compile(r'(token|secret|password|passwd|api[_-]?key|apikey|credential|private[_-]?key)', re.I)
# A credential field may hold a placeholder, a reference to a step, variable or secret, or the
# name of an authentication mode. Anything else is treated as a literal credential.
ALLOWED_CREDENTIAL_VALUE = re.compile(r'^\s*(|<[^<>]+>|N/A|none|disabled|default|no_change|bearer_token|basic_auth|api_key|oauth2|.*\{\{.*\}\}.*)\s*$', re.I | re.S)
TOKEN_SHAPES = (
    (re.compile(r'\b(ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{36}\b'), 'a GitHub token'),
    (re.compile(r'\bgithub_pat_[A-Za-z0-9_]{60,}\b'), 'a GitHub token'),
    (re.compile(r'\bxox[baprs]-[A-Za-z0-9-]{10,}\b'), 'a Slack token'),
    (re.compile(r'\bAKIA[0-9A-Z]{16}\b'), 'an AWS access key'),
    (re.compile(r'-----BEGIN [A-Z ]*PRIVATE KEY-----'), 'a private key'),
    (re.compile(r'\beyJ[A-Za-z0-9_-]{15,}\.eyJ[A-Za-z0-9_-]{15,}\.[A-Za-z0-9_-]{10,}'), 'a JSON web token'),
    (re.compile(r'(?i)\b(bearer|basic)\s+[A-Za-z0-9+/=_-]{20,}'), 'an Authorization header value'),
)
EMAIL = re.compile(r'[A-Za-z0-9._%+-]+@([A-Za-z0-9.-]+\.[A-Za-z]{2,})')
PLACEHOLDER_EMAIL_DOMAINS = re.compile(r'(^|\.)(example\.(com|org|net)|domain\.(com|tld)|thehive\.local|.*\.local|toreplace)$', re.I)
PRIVATE_IP = re.compile(r'\b(10\.\d{1,3}\.\d{1,3}\.\d{1,3}|192\.168\.\d{1,3}\.\d{1,3}|172\.(1[6-9]|2\d|3[01])\.\d{1,3}\.\d{1,3})\b')


def workflow_export_files() -> List[Path]:
    files = []
    for folder in [Path('integrations/generic/thehive/workflows')] + sorted(Path('integrations/vendors').glob('*/thehive/workflows')):
        if folder.is_dir():
            files += [p for p in sorted(folder.iterdir())
                      if p.suffix in ('.yml', '.yaml') and not p.name.startswith('_')]
    return files


def check_workflow_exports() -> None:
    """A workflow export must not carry the credentials or identifiers of the instance it came from."""
    for path in workflow_export_files():
        try:
            raw = path.read_text(encoding='utf-8')
            data = yaml.safe_load(raw)
        except (OSError, yaml.YAMLError) as e:
            error(f"{path}: cannot be read as YAML ({e})")
            continue
        if not isinstance(data, dict) or not isinstance(data.get('workflow'), dict):
            continue
        if data.get('organisation'):
            error(f"{path}: carries the organisation id of the instance it was exported from")
        for key in ('created_by', 'modified_by'):
            value = data.get(key)
            match = EMAIL.search(value) if isinstance(value, str) else None
            if match and not PLACEHOLDER_EMAIL_DOMAINS.search(match.group(1)):
                error(f"{path}: {key} holds a personal email address")
        for pattern, label in TOKEN_SHAPES:
            if pattern.search(raw):
                error(f"{path}: contains what looks like {label}")
        if PRIVATE_IP.search(raw):
            warning(f"{path}: contains a private IP address")
        for field, text in walk_strings(data):
            key = field.rsplit('.', 1)[-1]
            # Scripts name their own variables freely: only parameters are checked by name
            if CREDENTIAL_KEY.search(key) and len(text) < 500 and not ALLOWED_CREDENTIAL_VALUE.match(text):
                error(f"{path} › {key}: a credential field holds a literal value instead of a placeholder")


# --------------------------------------------------------------------------------------------
# External links (--online)
# --------------------------------------------------------------------------------------------

def request_status(url: str) -> Optional[str]:
    """None when the url answers, else a short reason."""
    headers = {'User-Agent': 'Mozilla/5.0 (compatible; link-check)', 'Accept': '*/*'}
    for method in ('HEAD', 'GET'):
        try:
            request = urllib.request.Request(url, method=method, headers=headers)
            with urllib.request.urlopen(request, timeout=20) as response:
                if response.status < 400:
                    return None
                reason = f"HTTP {response.status}"
        except urllib.error.HTTPError as e:
            # Refused to an automated client is not a dead link
            if e.code in (401, 403, 405, 406, 429, 999):
                return None if method == 'GET' or e.code != 405 else 'HTTP 405'
            reason = f"HTTP {e.code}"
        except Exception as e:  # DNS, TLS, timeout
            reason = type(e).__name__
    return reason


def check_external_urls(external_urls: Dict[str, str]) -> None:
    urls = [u for u in sorted(external_urls)
            if not PLACEHOLDER_HOSTS.search(urlsplit(u).hostname or '') and urlsplit(u).scheme in ('http', 'https')]
    print(f"Requesting {len(urls)} external links...")
    with ThreadPoolExecutor(max_workers=12) as pool:
        for url, reason in zip(urls, pool.map(request_status, urls)):
            if reason:
                warning(f"{external_urls[url]}: link does not answer ({reason}): {url[:160]}")


# --------------------------------------------------------------------------------------------

def main() -> None:
    parser = argparse.ArgumentParser(description='Safety and link checks on the content and the generated catalogs')
    parser.add_argument('--online', action='store_true', help='Also request every external link (warnings only)')
    parser.add_argument('--max-warnings', type=int, default=40, help='Warnings printed before the rest is only counted')
    args = parser.parse_args()

    external_urls: Dict[str, str] = {}
    check_symlinks()
    check_svg_files()
    check_generated_catalogs(external_urls)
    check_declared_urls(external_urls)
    check_workflow_exports()
    if args.online:
        check_external_urls(external_urls)

    for message in warnings[:args.max_warnings]:
        print(f"warning: {message}")
    if len(warnings) > args.max_warnings:
        print(f"warning: ... and {len(warnings) - args.max_warnings} more")
    for message in errors:
        print(f"error: {message}")
    print(f"\n{len(errors)} error(s), {len(warnings)} warning(s)")
    sys.exit(1 if errors else 0)


if __name__ == '__main__':
    main()
