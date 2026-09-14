"""Validate installable metadata, bundled Markdown links, and shell syntax."""
from pathlib import Path
import re
import subprocess
from urllib.parse import unquote, urlsplit

import yaml

ROOT = Path(__file__).resolve().parents[1]
errors = []
skills = sorted((ROOT / 'skills').iterdir())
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
print(f'Validated {len(skills)} skills, bundled links, metadata, and shell syntax.')
