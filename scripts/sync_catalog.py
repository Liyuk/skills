#!/usr/bin/env python3
"""Generate or check user-facing catalog artifacts without changing skill methods."""
import argparse
import json
from pathlib import Path
import re

import yaml

START = '<!-- skills-catalog:start -->'
END = '<!-- skills-catalog:end -->'
ORIGINS = {'migrated': '既有技能迁入', 'distilled': '素材提炼', 'navigation': '导航入口'}
ORIGINS_EN = {'migrated': 'Migrated from an existing skill repo', 'distilled': 'Distilled from source notes', 'navigation': 'Navigation entrypoint'}
CALIBRATION = {'source-backed': '有作者来源，适配未全量校准', 'partial': '部分条件经本人确认', 'candidate': '候选，待本人校准', 'not-applicable': '导航职责'}
CALIBRATION_EN = {'source-backed': 'Source-backed; task adaptation not fully author-calibrated', 'partial': 'Partially confirmed by author', 'candidate': 'Candidate; pending author calibration', 'not-applicable': 'Navigation role'}
BEHAVIOR = {'structure-only': '结构检查', 'instruction-smoke': '有限指令冒烟', 'needs-retest': '本轮改动待行为重测'}
BEHAVIOR_EN = {'structure-only': 'Structure check', 'instruction-smoke': 'Limited instruction smoke check', 'needs-retest': 'Behavioral retest pending'}
REQUIRED = ['display_name', 'display_name_en', 'short_description', 'core_judgment', 'core_judgment_en', 'when_to_use', 'input_example', 'result_example', 'boundary', 'boundary_en', 'group', 'validation_report']


def cell(value: str) -> str:
    return value.replace('|', '\\|').replace('\n', ' ')


def read_readme(root: Path, name: str) -> str:
    path = root / name
    if not path.is_file():
        raise ValueError(f'missing {name}')
    return path.read_text()


def neighboring_skills(text: str, names: set[str]) -> set[str]:
    return {name for name in names if re.search(r'(?<![A-Za-z0-9-])' + re.escape(name) + r'(?![A-Za-z0-9-])', text)}


def render(root: Path) -> dict[str, str]:
    root = root.resolve()
    data = json.loads((root / 'catalog/skills.json').read_text())
    if not isinstance(data, dict) or not isinstance(data.get('skills'), list):
        raise ValueError('catalog skills must be a list')
    version = data.get('version')
    if not isinstance(version, str) or not re.fullmatch(r'\d+\.\d+\.\d+', version):
        raise ValueError('catalog version must be semantic x.y.z')
    names = set()
    entries = data['skills']
    for e in entries:
        if not isinstance(e, dict):
            raise ValueError('invalid catalog entry')
        name = e.get('name')
        if not isinstance(name, str) or not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', name) or len(name) > 64:
            raise ValueError('invalid skill name')
        if name in names:
            raise ValueError('duplicate skill name: ' + name)
        names.add(name)
        if e.get('path') != 'skills/' + name:
            raise ValueError('skill path must match name: ' + name)
        if e.get('invocation') not in ['explicit', 'automatic']:
            raise ValueError('invalid invocation: ' + name)
        for field in REQUIRED:
            if not isinstance(e.get(field), str) or not e[field].strip():
                raise ValueError(f'{name}: missing {field}')
        for field, labels in [('origin', ORIGINS), ('author_calibration', CALIBRATION), ('behavior_validation', BEHAVIOR)]:
            if not isinstance(e.get(field), str) or e[field] not in labels:
                raise ValueError(f'{name}: invalid {field}')
        report = Path(e['validation_report'])
        if report.is_absolute() or '..' in report.parts or report.parts[:1] != ('evals',):
            raise ValueError(f'{name}: report path must stay in evals')
        if not (root / report).is_file():
            raise ValueError(f'{name}: missing validation report')

    english_readme = read_readme(root, 'README.md')
    chinese_readme = read_readme(root, 'README.zh-CN.md')
    for filename, content in [('README.md', english_readme), ('README.zh-CN.md', chinese_readme)]:
        if content.count(START) != 1 or content.count(END) != 1 or content.index(END) < content.index(START):
            raise ValueError(f'{filename} requires one ordered catalog marker pair')
    for e in entries:
        if neighboring_skills(e['boundary'], names) != neighboring_skills(e['boundary_en'], names):
            raise ValueError(f"{e['name']}: boundary and boundary_en name different neighboring skills")
    outputs = {}
    rows_en = ['| Skill | Core judgment | Use instead | Behavior check |', '| --- | --- | --- | --- |']
    rows_zh = ['| 指令 / 技能 | 核心判断 | 改用 | 行为验证 |', '| --- | --- | --- | --- |']
    groups = list(dict.fromkeys(e['group'] for e in entries))
    for group in groups:
        for e in entries:
            if e['group'] == group:
                rows_en.append(f"| [/{e['name']}]({e['path']}/SKILL.md) · {cell(e['display_name_en'])} · [Usage guide](docs/skills/{e['name']}.md) | {cell(e['core_judgment_en'])} | {cell(e['boundary_en'])} | {BEHAVIOR_EN[e['behavior_validation']]} |")
                rows_zh.append(f"| [/{e['name']}]({e['path']}/SKILL.md) · {cell(e['display_name'])} · [使用说明](docs/skills/{e['name']}.md) | {cell(e['core_judgment'])} | {cell(e['boundary'])} | {BEHAVIOR[e['behavior_validation']]} |")
    for filename, content, rows in [('README.md', english_readme, rows_en), ('README.zh-CN.md', chinese_readme, rows_zh)]:
        a = content.index(START) + len(START)
        b = content.index(END)
        outputs[filename] = content[:a] + '\n\n' + '\n'.join(rows) + '\n\n' + content[b:]

    method_rows = ['# Method Map', '', 'Generated from `catalog/skills.json`. Use this table for navigation; read the target skill\'s `SKILL.md` before describing exact behavior or skipping steps. Multi-step paths live in [Task Flows](task-flows.md).', '', '| User Task | Skill | Boundary & Core Judgment |', '| --- | --- | --- |']
    for e in entries:
        name = e['name']
        short_en = e.get('short_description_en') or e['short_description']
        if name != 'ask-liyuk':
            method_rows.append(f"| {cell(short_en)} | {name} | {cell(e['boundary_en'])} {cell(e['core_judgment_en'])} |")
        mode_en = 'Explicit invocation only; will not auto-trigger.' if e['invocation'] == 'explicit' else 'May be invoked explicitly or discovered automatically by the agent.'
        short_en = e.get('short_description_en') or e['short_description']
        outputs[f'docs/skills/{name}.md'] = f'''<!-- Generated by scripts/sync_catalog.py; edit catalog/skills.json. -->
# {e['display_name_en']} (`{name}`)

**Language:** English-first entrypoint; responds automatically in Chinese when you write in Chinese.

## Purpose

{short_en}. {e['core_judgment_en']}.

## When to Use

{mode_en}

**Boundary / Use instead:** {e['boundary_en']}

## Invocation

- **Claude Code (file install):** `/{name}` (with plugin install, prefix with the plugin name, e.g. `/liyuk-skills:{name}`)
- **Codex:** `${name}`

## Quality Check

Verify that the output honors this core judgment: **{e['core_judgment_en']}**. If it only fills a template, raises non-decision-changing points, or makes unsupported claims, log the input and failure mode and tighten the method.

## Provenance & Validation

- **Origin:** {ORIGINS_EN[e['origin']]}.
- **Author calibration:** {CALIBRATION_EN[e['author_calibration']]}.
- **Behavior validation:** {BEHAVIOR_EN[e['behavior_validation']]}; see [validation report](../../{e['validation_report']}).

Read the full method and on-demand references in [SKILL.md](../../{e['path']}/SKILL.md). Migration, author calibration, and behavior checks are separate dimensions and do not prove universal effectiveness.
'''
        meta_path = root / e['path'] / 'agents/openai.yaml'
        meta = yaml.safe_load(meta_path.read_text()) if meta_path.is_file() else {}
        if not isinstance(meta, dict):
            raise ValueError(f'{name}: invalid client metadata')
        interface = meta.setdefault('interface', {})
        if not isinstance(interface, dict):
            raise ValueError(f'{name}: invalid client interface')
        interface.update(
            display_name=e.get('display_name_en') or e['display_name'],
            short_description=e.get('short_description_en') or e['short_description'],
        )
        policy = meta.setdefault('policy', {})
        if not isinstance(policy, dict):
            raise ValueError(f'{name}: invalid client policy')
        if e['invocation'] == 'explicit':
            policy['allow_implicit_invocation'] = False
        elif 'allow_implicit_invocation' in policy:
            policy['allow_implicit_invocation'] = True
        if not policy:
            meta.pop('policy', None)
        outputs[e['path'] + '/agents/openai.yaml'] = yaml.safe_dump(meta, allow_unicode=True, sort_keys=False)
    if 'ask-liyuk' in names:
        outputs['skills/ask-liyuk/references/method-map.md'] = '\n'.join(method_rows) + '\n'
    plugin = json.loads((root / '.claude-plugin/plugin.json').read_text())
    if not isinstance(plugin, dict):
        raise ValueError('plugin must be an object')
    plugin.update(version=version, skills=['./' + e['path'] for e in entries])
    outputs['.claude-plugin/plugin.json'] = json.dumps(plugin, ensure_ascii=False, indent=2) + '\n'
    return outputs


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--check', action='store_true')
    mode.add_argument('--write', action='store_true')
    args = parser.parse_args()
    try:
        outputs = render(args.root)
        drift = []
        for relative, text in outputs.items():
            path = args.root / relative
            if not path.is_file() or path.read_text() != text:
                drift.append(relative)
                if args.write:
                    path.parent.mkdir(parents=True, exist_ok=True)
                    path.write_text(text)
        if drift and args.check:
            print('Catalog drift: ' + ', '.join(drift))
            return 1
        print(('Updated' if args.write else 'Checked') + f' {len(outputs)} catalog artifacts.')
        return 0
    except (OSError, ValueError, yaml.YAMLError) as exc:
        print('ERROR:', exc)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
