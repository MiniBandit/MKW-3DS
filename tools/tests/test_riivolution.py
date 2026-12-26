#!/usr/bin/env python3
# SPDX-License-Identifier: LicenseRef-MKW3DS
# Copyright (c) 2026 MiniBandit. See licenses/MKW3DS-LICENSE.txt.
"""tools/riivolution.py on a made-up mod (no game files): options and
defaults, file and folder patches, case-insensitive SD paths, skipped code
patches, and swapping files in and back out.

    python3 tools/tests/test_riivolution.py
"""
import sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import riivolution as r

XML = '''<wiidisc version="1" root="/MyMod">
 <id game="RMC"/>
 <options><section name="My Mod">
  <option name="Tracks" default="1"><choice name="On"><patch id="tracks"/></choice></option>
  <option name="Music" default="0"><choice name="On"><patch id="music"/></choice></option>
  <option name="Code" default="1"><choice name="On"><patch id="code"/></choice></option>
 </section></options>
 <patch id="tracks">
  <file disc="/Race/Course/castle_course.szs" external="tracks/castle.szs"/>
  <file disc="/Race/Course/{$__gameid}_new.szs" external="/Tracks/castle.szs" create="true"/>
 </patch>
 <patch id="music"><folder disc="/sound/strm" external="/music"/></patch>
 <patch id="code"><memory offset="0x80001000" value="60000000"/><file disc="/rel/StaticR.rel" external="tracks/castle.szs"/></patch>
</wiidisc>'''


def main():
    with tempfile.TemporaryDirectory() as tmp:
        t = Path(tmp)
        for d in ('mods/riivolution', 'mods/MyMod/Tracks', 'mods/MyMod/music', 'x/Race/Course', 'x/sound/strm'):
            (t / d).mkdir(parents=True)
        (t / 'mods/riivolution/MyMod.xml').write_text(XML)
        (t / 'mods/MyMod/Tracks/castle.szs').write_text('MOD')
        (t / 'mods/MyMod/music/n.brstm').write_text('SONG')
        (t / 'x/Race/Course/castle_course.szs').write_text('ORIG')
        (t / 'x/sound/strm/n.brstm').write_text('ORIGSONG')
        files, warnings, summary = r.plan(t / 'mods')
        assert set(files) == {'Race/Course/castle_course.szs', 'Race/Course/RMC_new.szs'}, files
        assert any('memory' in w for w in warnings) and any('StaticR' in w for w in warnings), warnings
        assert 'Music = Disabled' in (t / 'mods/choices.txt').read_text()
        a = r.Applier(t / 'x', t / 'state')
        assert a.apply(files, summary, r.fingerprint(files)) == []
        assert (t / 'x/Race/Course/castle_course.szs').read_text() == 'MOD'
        assert (t / 'x/Race/Course/RMC_new.szs').read_text() == 'MOD'
        c = t / 'mods/choices.txt'
        c.write_text(c.read_text().replace('Music = Disabled', 'Music = On'))
        files2, _, _ = r.plan(t / 'mods')
        assert 'sound/strm/n.brstm' in files2 and r.fingerprint(files2) != r.fingerprint(files)
        a.restore()
        assert (t / 'x/Race/Course/castle_course.szs').read_text() == 'ORIG'
        assert not (t / 'x/Race/Course/RMC_new.szs').exists()
    print('riivolution: ok')


if __name__ == '__main__':
    main()
