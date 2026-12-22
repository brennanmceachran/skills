"""Validate the plugins, installable metadata, bundled Markdown links, and shell syntax."""
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import unquote, urlsplit

import yaml

ROOT = Path(__file__).resolve().parents[1]
errors = []


def read(path):
    try:
        return json.loads(path.read_text())
    except (OSError, ValueError) as exc:
        errors.append(f'{path.relative_to(ROOT)}: {exc}')
        return {}


# A plugin follows agent-plugins.org 1.0.0 (Codex rejects 1.1.0 so far). Claude Code reads its own two files
# beside the standard ones, so they must say the same.
SCHEMAS = 'https://agent-plugins.org/schemas/1.0.0/'
FIELDS = {'$schema', 'name', 'version', 'description', 'author', 'homepage', 'repository', 'license', 'keywords', 'extensions'}
plugins = sorted(p for p in (ROOT / 'plugins').iterdir() if p.is_dir())
listed = {e.get('source'): e for e in read(ROOT / '.claude-plugin/marketplace.json').get('plugins', [])
          if isinstance(e.get('source'), str)}
for plugin in plugins:
    standard, claude = read(plugin / 'plugin.json'), read(plugin / '.claude-plugin/plugin.json')
    entry = listed.pop(f'./plugins/{plugin.name}', {})
    if standard.get('$schema') != SCHEMAS + 'plugin.schema.json' or set(standard) - FIELDS:
        errors.append(f'{plugin.name}: plugin.json is not Agent Plugins 1.0.0')
    for field, value in (('name', plugin.name), ('description', standard.get('description'))):
        if not value or any(d.get(field) != value for d in (standard, claude, entry)):
            errors.append(f'{plugin.name}: {field} differs between plugin.json, .claude-plugin/plugin.json and the marketplace')
    if (plugin / 'mcp.json').exists() or (plugin / '.mcp.json').exists():
        mcp = read(plugin / 'mcp.json')
        if mcp.get('$schema') != SCHEMAS + 'mcp.schema.json':
            errors.append(f'{plugin.name}: mcp.json is not Agent Plugins 1.0.0')
        servers = {name: {**s, 'type': 'http' if s.get('type') == 'streamable-http' else s.get('type')}
                   for name, s in mcp.get('mcpServers', {}).items()}
        if servers != read(plugin / '.mcp.json').get('mcpServers'):
            errors.append(f'{plugin.name}: mcp.json and .mcp.json list different servers')
errors += [f'marketplace.json: no folder for {source}' for source in listed]

skills = sorted([*(ROOT / 'skills').iterdir(), *(ROOT / 'plugins').glob('*/skills/*')], key=lambda s: s.name)
errors += [f'{a.name}: two skills with this name' for a, b in zip(skills, skills[1:]) if a.name == b.name]
for skill in skills:
    entry = skill / 'SKILL.md'
    if not entry.is_file():
        errors.append(f'{skill.name}: missing SKILL.md')
        continue
    match = re.match(r'^---\n(.*?)\n---\n', entry.read_text(), re.S)
    try:
        data = yaml.safe_load(match[1]) if match else None
        assert isinstance(data, dict), 'missing frontmatter'
        assert data.get('name') == skill.name, 'name must match directory'
        assert re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', skill.name), 'invalid name'
        assert len(skill.name) <= 64, 'name too long'
        description = data.get('description')
        assert isinstance(description, str) and 0 < len(description.strip()) <= 1024, 'invalid description'
    except (yaml.YAMLError, AssertionError) as exc:
        errors.append(f'{entry.relative_to(ROOT)}: {exc}')
    for path in skill.rglob('*.md'):
        prose = re.sub(r'```.*?```|`[^`\n]*`', '', path.read_text(), flags=re.S)
        for target in re.findall(r'\]\(([^\s)]+)\)', prose):
            target = target.strip('<>')
            parsed = urlsplit(target)
            if parsed.scheme or not parsed.path:
                continue
            resolved = (path.parent / unquote(parsed.path)).resolve()
            if not resolved.is_relative_to(skill.resolve()) or not resolved.exists():
                errors.append(f'{path.relative_to(ROOT)}: missing/nonbundled link {target}')
    for path in skill.rglob('*.yaml'):
        try:
            yaml.safe_load(path.read_text())
        except yaml.YAMLError as exc:
            errors.append(f'{path.relative_to(ROOT)}: {exc}')
    for path in skill.rglob('*.sh'):
        result = subprocess.run(['bash', '-n', str(path)], text=True, capture_output=True)
        if result.returncode:
            errors.append(result.stderr.strip())
if errors:
    raise SystemExit('\n'.join(errors))
print(f'Validated {len(plugins)} plugins, {len(skills)} skills, bundled links, metadata, and shell syntax.')
