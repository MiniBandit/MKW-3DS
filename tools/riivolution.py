#!/usr/bin/env python3
# SPDX-License-Identifier: LicenseRef-MKW3DS
# Copyright (c) 2026 MiniBandit. See licenses/MKW3DS-LICENSE.txt.
"""Riivolution mods for the builder: file mods swapped into the disc's files.

The builder converts the disc's files into the 3DS game on the player's
computer, so a mod that replaces files (custom tracks in existing slots,
textures, music, character and kart models) can be built in: copy the mod as
it sits on a Wii's SD card (its riivolution/*.xml and its data folder) into
the builder's mods/ folder. Patches to the Wii's code (<memory>, game code
files) cannot apply to the 3DS game, which is rewritten code; they are listed
and skipped.

mods/choices.txt holds each option's choice (made with the option's default
the first time); edit it and run the builder again. Changing mods or choices
converts everything again.

    riivolution.py MODS_DIR            lists the options and what would apply
"""
import hashlib, json, posixpath, re, shutil, sys
import xml.etree.ElementTree as ET
from pathlib import Path

# Riivolution's built-in path parameters for Mario Kart Wii (USA).
BUILTIN = {'__gameid': 'RMC', '__region': 'E', '__maker': '01'}
# Files that are the Wii's code: nothing in the 3DS game reads them.
CODE = ('sys/', 'rel/')
CHOICES = 'choices.txt'


def _find(root, relative):
    """root/relative, matching each part's case as the Wii's SD card (FAT) does."""
    path = Path(root)
    for part in [p for p in relative.split('/') if p]:
        exact = path / part
        if exact.exists():
            path = exact
            continue
        if not path.is_dir():
            return None
        match = next((c for c in path.iterdir() if c.name.lower() == part.lower()), None)
        if match is None:
            return None
        path = match
    return path


def _params(text, params):
    return re.sub(r'\{\$([A-Za-z0-9_]+)\}', lambda m: params.get(m.group(1), m.group(0)), text or '')


def _sd_path(root, external, params):
    """An external path: on the SD card, under the patch's root."""
    external = _params(external, params)
    return posixpath.normpath(posixpath.join('/', (root or '/').strip('/'), external.lstrip('/')))


class Mod:
    """One riivolution XML: its options and patches."""

    def __init__(self, xml_path):
        self.xml = Path(xml_path)
        self.name = self.xml.stem
        tree = ET.parse(self.xml).getroot()
        self.root = tree.get('root', '/')
        self.game = next((i.get('game') for i in tree.iter('id')), None)
        self.options = []  # (section, option, default index, [(choice name, [(patch id, params)])])
        for section in tree.iter('section'):
            for option in section.iter('option'):
                choices = []
                for choice in option.iter('choice'):
                    refs = []
                    for ref in choice.iter('patch'):
                        params = dict(BUILTIN)
                        params.update({p.get('name'): p.get('value', '') for p in ref.iter('param')})
                        refs.append((ref.get('id'), params))
                    choices.append((choice.get('name', f'Choice {len(choices) + 1}'), refs))
                try:
                    default = int(option.get('default', '0'))
                except ValueError:
                    default = 0
                self.options.append((section.get('name', ''), option.get('name', option.get('id', '')), default, choices))
        self.patches = {p.get('id'): p for p in tree.findall('patch')}

    def key(self, option):
        return f'[{self.name}] {option}'


def find_mods(mods_dir):
    """Every riivolution XML under mods_dir, in name order."""
    mods_dir = Path(mods_dir)
    if not mods_dir.is_dir():
        return []
    xmls = [p for p in mods_dir.rglob('*.xml') if p.parent.name.lower() == 'riivolution' and not p.name.startswith('._')]
    return [Mod(p) for p in sorted(xmls)]


def read_choices(mods_dir, mods):
    """{option key: choice name}, writing choices.txt with defaults for options it lacks."""
    path = Path(mods_dir) / CHOICES
    chosen = {}
    if path.is_file():
        for line in path.read_text(encoding='utf-8', errors='replace').splitlines():
            line = line.split('#', 1)[0].strip()
            if '=' in line:
                key, value = line.rsplit('=', 1)
                chosen[key.strip()] = value.strip()
    lines = ['# Riivolution mods in this folder: one line per option. Put the choice you want',
             '# after "=" (one of those listed after #), or Disabled, then run the builder again.',
             '# Changing a choice converts the game files again (as long as the first build).', '']
    for mod in mods:
        for section, option, default, choices in mod.options:
            key = mod.key(option)
            names = [c[0] for c in choices]
            if key not in chosen:
                chosen[key] = names[default - 1] if 0 < default <= len(names) else 'Disabled'
            lines.append(f"{key} = {chosen[key]}    # {', '.join(['Disabled', *names])}")
    if mods:
        path.write_text('\n'.join(lines) + '\n', encoding='utf-8')
    return chosen


def plan(mods_dir):
    """What the chosen options do: (files, warnings, summary).

    files: {disc path (no leading /): (source file, create)} in patch order, a
    later patch replacing an earlier one. summary: the options in use."""
    mods_dir = Path(mods_dir)
    mods = find_mods(mods_dir)
    chosen = read_choices(mods_dir, mods)
    files, warnings, summary = {}, [], []
    for mod in mods:
        if mod.game and not mod.game.upper().startswith('RMC'):
            warnings.append(f'{mod.xml.name}: for game {mod.game}, not Mario Kart Wii: skipped')
            continue
        for section, option, default, choices in mod.options:
            want = chosen.get(mod.key(option), 'Disabled')
            if want.lower() == 'disabled':
                continue
            choice = next((c for c in choices if c[0].lower() == want.lower()), None)
            if choice is None:
                warnings.append(f'{mod.key(option)}: no choice named "{want}" (choices: {", ".join(c[0] for c in choices)}): off')
                continue
            summary.append(f'{mod.key(option)} = {choice[0]}')
            for patch_id, params in choice[1]:
                patch = mod.patches.get(patch_id)
                if patch is None:
                    warnings.append(f'{mod.xml.name}: patch "{patch_id}" is missing: skipped')
                    continue
                root = patch.get('root', mod.root)
                for item in patch:
                    kind = item.tag
                    create = item.get('create', 'false').lower() == 'true'
                    if kind == 'file':
                        if item.get('offset') or item.get('length'):
                            warnings.append(f'{patch_id}: a partial file patch of {item.get("disc")} cannot apply: skipped')
                            continue
                        disc = _params(item.get('disc', ''), params).lstrip('/')
                        source = _find(mods_dir, _sd_path(root, item.get('external', ''), params))
                        if not disc or source is None or not source.is_file():
                            warnings.append(f'{patch_id}: {item.get("external")} not found in the mods folder: skipped')
                            continue
                        files[disc] = (source, create)
                    elif kind == 'folder':
                        disc = _params(item.get('disc', ''), params).strip('/')
                        source = _find(mods_dir, _sd_path(root, item.get('external', ''), params))
                        if source is None or not source.is_dir():
                            warnings.append(f'{patch_id}: folder {item.get("external")} not found in the mods folder: skipped')
                            continue
                        recursive = item.get('recursive', 'true').lower() != 'false'
                        found = source.rglob('*') if recursive else source.glob('*')
                        for f in sorted(found):
                            if f.is_file() and not f.name.startswith('._'):
                                files[posixpath.join(disc, f.relative_to(source).as_posix()) if disc else f.relative_to(source).as_posix()] = (f, create)
                    elif kind in ('memory', 'dolphin', 'savegame'):
                        what = {'memory': 'a code patch (memory)', 'dolphin': 'a Dolphin patch',
                                'savegame': 'a save game redirect'}[kind]
                        warnings.append(f'{patch_id}: {what} cannot apply to the 3DS game: skipped')
    for disc in [d for d in files if d.lower().startswith(CODE) or d.lower() in ('main.dol', 'boot.bin', 'bi2.bin')]:
        warnings.append(f'{disc}: the Wii\'s game code: nothing in the 3DS game reads it: skipped')
        del files[disc]
    return files, warnings, summary


def fingerprint(files):
    """The mods' fingerprint: which disc files become which bytes."""
    digest = hashlib.sha256()
    for disc in sorted(files):
        digest.update(disc.lower().encode() + b'\0' + hashlib.sha256(Path(files[disc][0]).read_bytes()).digest())
    return digest.hexdigest()[:16] if files else ''


class Applier:
    """Swaps mod files into an extracted disc tree and back.

    The original of each replaced file is kept in originals/; record.json
    lists what was replaced or created, so a later build can undo it."""

    def __init__(self, extracted, state):
        self.extracted, self.state = Path(extracted), Path(state)
        self.record_path = self.state / 'record.json'
        self.originals = self.state / 'originals'

    def record(self):
        if self.record_path.is_file():
            return json.loads(self.record_path.read_text())
        return {'fingerprint': '', 'replaced': [], 'created': [], 'summary': []}

    def restore(self):
        """Put every original back and remove created files."""
        r = self.record()
        for disc in r['replaced']:
            original = self.originals / disc
            target = self.extracted / disc
            if original.is_file():
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(original, target)
        for disc in r['created']:
            (self.extracted / disc).unlink(missing_ok=True)
        shutil.rmtree(self.originals, ignore_errors=True)
        self.record_path.unlink(missing_ok=True)

    def apply(self, files, summary=(), fp=''):
        """Swap in every file whose disc file exists (or is created); returns
        the disc paths still waiting for their disc file to be extracted."""
        r = self.record()
        r['fingerprint'], r['summary'] = fp, list(summary)
        pending = []
        for disc, (source, create) in files.items():
            target = _find(self.extracted, disc)
            if target is None:
                if not create:
                    pending.append(disc)
                    continue
                target = self.extracted / disc
                if disc not in r['created']:
                    r['created'].append(disc)
            rel = target.relative_to(self.extracted).as_posix()
            data = Path(source).read_bytes()
            if target.is_file() and target.read_bytes() == data:
                continue
            if target.is_file() and rel not in r['replaced'] and rel not in r['created']:
                (self.originals / rel).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(target, self.originals / rel)
                r['replaced'].append(rel)
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
        self.state.mkdir(parents=True, exist_ok=True)
        self.record_path.write_text(json.dumps(r, indent=1) + '\n')
        return pending


def main(argv):
    if len(argv) != 1:
        sys.exit(__doc__)
    files, warnings, summary = plan(argv[0])
    for line in summary:
        print('on:', line)
    for disc, (source, create) in files.items():
        print(f'{disc} <- {source}{" (new file)" if create else ""}')
    for w in warnings:
        print('warning:', w)
    print('fingerprint:', fingerprint(files) or 'none')


if __name__ == '__main__':
    main(sys.argv[1:])
