#!/usr/bin/env python3
"""Incremental native ARM11 build. No game data downloaded or embedded by default."""

import argparse
import concurrent.futures
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

from build_hardware_sdk import build_citro3d
from devkitpro import arm, root as devkitpro_root, tool

ROOT = Path(__file__).resolve().parents[1]


def source_signature(signature, source):
    """Hash shared compile inputs and source contents, even when mtimes are preserved."""
    digest = hashlib.sha256(signature.encode() + b"\0")
    digest.update(source.read_bytes())
    return digest.hexdigest()


def build_cfl(output, dkp):
    """The bundled CFL Mii library (vendor/cfl-mii) with its own head shader."""
    source = ROOT / "vendor/cfl-mii/source"
    folder = output / "native-mii"
    folder.mkdir(parents=True, exist_ok=True)
    shbin = folder / "vshader.shbin"
    subprocess.run([str(tool("picasso")), "-o", str(shbin), str(source / "vshader.v.pica")], check=True)
    data = shbin.read_bytes()
    header = (
        "#pragma once\n#include <stdint.h>\n#include <stddef.h>\n"
        "static const uint8_t vshader_shbin[] __attribute__((aligned(4)))={"
        + ",".join(map(str, data))
        + "};\nstatic const size_t vshader_shbin_size=sizeof(vshader_shbin);\n"
    )
    target = folder / "vshader_shbin.h"
    if not target.is_file() or target.read_text() != header:
        target.write_text(header)
    flags = [
        "-march=armv6k", "-mtune=mpcore", "-mfloat-abi=hard", "-mtp=soft", "-O2", "-g",
        "-mword-relocations", "-ffunction-sections", "-fdata-sections", "-D__3DS__",
        "-I" + str(ROOT / "vendor/cfl-mii/include"), "-I" + str(ROOT / "vendor/citro3d/include"),
        "-I" + str(dkp / "libctru/include"), "-I" + str(folder),
    ]
    obj = folder / "cfl_mii.o"
    stamp = folder / "cfl_mii.sig"
    signature = hashlib.sha256(" ".join(flags).encode() + (source / "cfl_mii.c").read_bytes()
                               + header.encode() + (ROOT / "vendor/cfl-mii/include/cfl_mii.h").read_bytes()).hexdigest()
    library = folder / "libCFL.a"
    if not library.is_file() or not stamp.is_file() or stamp.read_text() != signature:
        subprocess.run([str(arm("arm-none-eabi-gcc")), *flags, "-c", str(source / "cfl_mii.c"), "-o", str(obj)], check=True)
        library.unlink(missing_ok=True)
        subprocess.run([str(arm("arm-none-eabi-ar")), "rcs", str(library), str(obj)], check=True)
        stamp.write_text(signature)
    return library


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--jobs", type=int, default=6)
    # Release builds omit test hooks, logs, engine assert text, and build paths.
    parser.add_argument("--release", action="store_true")
    parser.add_argument(
        "--external-assets",
        action="store_true",
        help="3DSX test program using an existing compatible SD asset set",
    )
    args = parser.parse_args()

    dkp = devkitpro_root()
    output = ROOT / "build"
    output.mkdir(exist_ok=True)
    citro = build_citro3d(output, dkp)
    kinoko = ROOT / "vendor/kinoko"
    cxx = arm("arm-none-eabi-g++")

    from shader_outputs import check as check_shader_outputs
    from mii_shader import variant as mii_shader_variant
    for shader in ("mkw.v.pica", "effect.v.pica"):
        check_shader_outputs((ROOT / "src" / shader).read_text())
    # DVLE 2: the scene shader's native Mii head variant (tools/mii_shader.py).
    mii_shader = output / "mii.v.pica"
    mii_source = mii_shader_variant((ROOT / "src/mkw.v.pica").read_text())
    check_shader_outputs(mii_source)
    if not mii_shader.is_file() or mii_shader.read_text() != mii_source:
        mii_shader.write_text(mii_source)

    # DVLE 0: scene shader; DVLE 1: NW4R EF particles (src/effect.v.pica); DVLE 2: Mii heads.
    subprocess.run(
        [
            str(tool("picasso")),
            "-o",
            str(output / "mkw.shbin"),
            str(ROOT / "src/mkw.v.pica"),
            str(ROOT / "src/effect.v.pica"),
            str(mii_shader),
        ],
        check=True,
    )
    cfl = build_cfl(output, dkp)

    # The content stamp the update CIA checks against the SD card's content.txt.
    sys.path.insert(0, str(ROOT / "tools/release"))
    from build_cia import content_fingerprint, legacy_windows_fingerprint

    version_stamp = (
        "#pragma once\n"
        "// Converted game files this code expects (tools/release/build_cia.py).\n"
        f'#define MKW_CONTENT "{content_fingerprint()}"\n'
        "// Written by Windows builders of 0.5.0 and 0.5.1 (npm.cmd in the recipe): also accepted.\n"
        f'#define MKW_CONTENT_WINDOWS_LEGACY "{legacy_windows_fingerprint()}"\n'
    )
    # Shown on the lower screen at start-up, so a console shows which update it runs.
    version_stamp += (
        f'#define MKW_VERSION "{(ROOT / "tools/release/VERSION").read_text().strip()}"\n'
    )

    # Shown once on the upper screen after an update (tools/release/WHATS_NEW.txt, src/main.cpp showWhatsNew):
    # at most 16 lines of 38 characters, to fit the screen with its heading.
    news = [
        line.rstrip()
        for line in (ROOT / "tools/release/WHATS_NEW.txt")
        .read_text(encoding="utf-8")
        .splitlines()
        if line.strip()
    ]
    if len(news) > 16 or any(
        len(line) > 38 or not line.isascii() or '"' in line or "\\" in line
        for line in news
    ):
        raise SystemExit(
            "WHATS_NEW.txt: at most 16 ASCII lines of 38 characters, "
            "no quotes or backslashes"
        )
    version_stamp += '#define MKW_WHATS_NEW "' + "\\n".join(news) + '"\n'
    # Online play: which source this game was built from (tools/build_id.py);
    # consoles race only others built from the same source.
    from build_id import build_id
    version_stamp += f'#define MKW_BUILD_ID "{build_id(ROOT)}"\n'
    # A test build shows a warning at start-up and a TEST BUILD label on the menus:
    # tools/release/TEST_BUILD holds its label (e.g. "0.8.0 test 1"); delete the
    # file for a release.
    test_file = ROOT / "tools/release/TEST_BUILD"
    test_label = test_file.read_text().strip().splitlines()[0].strip() if test_file.is_file() and test_file.read_text().strip() else ""
    if any(c in test_label for c in '"\\'):
        raise SystemExit("TEST_BUILD: no quotes or backslashes")
    version_stamp += f'#define MKW_TEST_BUILD "{test_label}"\n'
    # The GitHub update build (MKW_QUICK_UPDATE=1, .github/workflows/update-cia.yml).
    quick_update = "1" if os.environ.get("MKW_QUICK_UPDATE") == "1" else "0"
    version_stamp += f"#define MKW_QUICK_UPDATE {quick_update}\n"

    version_header = output / "content_version.hpp"
    if not version_header.is_file() or version_header.read_text() != version_stamp:
        version_header.write_text(version_stamp)
    shader_header = output / "shader_data.hpp"
    shader_header.write_text(
        "#pragma once\n#include <cstdint>\n"
        "alignas(4) static const uint8_t mkw_shader[]={"
        + ",".join(map(str, (output / "mkw.shbin").read_bytes()))
        + "};\n"
    )

    arch = ["-march=armv6k", "-mtune=mpcore", "-mfloat-abi=hard", "-mtp=soft"]
    flags = arch + [
        "-std=gnu++23",
        "-O2",
        "-g",
        "-D__3DS__",
        "-DREVOLUTION",
        "-mword-relocations",
        "-ffunction-sections",
        "-fdata-sections",
        "-fno-exceptions",
        "-fno-rtti",
        "-fcheck-new",
        "-fno-strict-aliasing",
        "-ffp-contract=off",
        "-Wall",
        "-Wno-psabi",
        "-I" + str(kinoko / "include"),
        "-I" + str(kinoko / "source"),
        "-I" + str(ROOT / "include"),
        "-I" + str(ROOT / "vendor/citro3d/include"),
        "-I" + str(ROOT / "vendor/cfl-mii/include"),
        "-I" + str(dkp / "libctru/include"),
        "-I" + str(output),
    ]
    if args.external_assets:
        flags.append("-DMKW_EXTERNAL_ASSETS")
    if args.release:
        flags += [
            "-DMKW_RELEASE",
            "-DKINOKO_QUIET",
            "-ffile-prefix-map=" + str(ROOT) + "/=",
        ]

    lto = ["-flto=auto"]
    codegen = [
        "-O2",
        "-g",
        "-mword-relocations",
        "-ffunction-sections",
        "-fdata-sections",
        "-fno-exceptions",
        "-fno-rtti",
        "-fno-strict-aliasing",
        "-ffp-contract=off",
    ]
    # The game's translation units (docs/MANUAL-PROGRAM-SOURCES.txt), plus the
    # update overlay that quick updates read.
    listed = (ROOT / "docs/MANUAL-PROGRAM-SOURCES.txt").read_text().split()
    sources = [ROOT / name for name in listed] + [ROOT / "src/overlay.cpp"]
    missing = [str(source) for source in sources if not source.is_file()]
    if missing:
        raise SystemExit("Missing program sources: " + ", ".join(missing))

    # All headers invalidate objects; conservative but reproducible.
    headers = (
        [shader_header, version_header]
        + list(kinoko.rglob("*.hh"))
        + list((ROOT / "include").rglob("*.hpp"))
        + list((ROOT / "vendor/citro3d/include").rglob("*.h"))
        + list((ROOT / "vendor/cfl-mii/include").rglob("*.h"))
        + list((dkp / "libctru/include").rglob("*.h"))
    )
    signature = hashlib.sha256(
        (
            " ".join(flags + lto)
            + subprocess.check_output([str(cxx), "--version"], text=True)
        ).encode()
        + b"".join(
            header.read_bytes()
            for header in sorted(headers)
            if not header.name.startswith("._")
        )
    ).hexdigest()
    signature_stamp = output / "compile-signature"

    def compile_source(source):
        obj = output / "obj" / source.relative_to(ROOT).with_suffix(".o")
        obj.parent.mkdir(parents=True, exist_ok=True)
        object_stamp = obj.with_suffix(".sig")
        current = source_signature(signature, source)
        if (
            not obj.exists()
            or not object_stamp.exists()
            or object_stamp.read_text() != current
        ):
            result = subprocess.run(
                [
                    str(cxx),
                    *flags,
                    *(lto if source.is_relative_to(kinoko) else []),
                    "-c",
                    str(source),
                    "-o",
                    str(obj),
                ],
                capture_output=True,
                text=True,
                errors="replace",
            )
            if result.returncode:
                raise RuntimeError(str(source) + "\n" + result.stdout + result.stderr)
            object_stamp.write_text(current)
            print(source.relative_to(ROOT), flush=True)
        return obj

    with concurrent.futures.ThreadPoolExecutor(max_workers=args.jobs) as pool:
        objects = list(pool.map(compile_source, sources))
    signature_stamp.write_text(signature)

    elf = output / "mkw-3ds.elf"
    # The background menu asset loader allocates LINEAR memory; src/linear_lock.cpp
    # serializes every LINEAR heap call, including those made inside Citro3D/libctru.
    wraps = [
        "-Wl,--wrap=" + name
        for name in (
            "linearAlloc",
            "linearMemAlign",
            "linearRealloc",
            "linearGetSize",
            "linearFree",
            "linearSpaceFree",
            "fopen",
        )
    ]
    # The response file avoids Windows command-line limits for ~240 object paths.
    objects_file = output / "objects.rsp"
    objects_file.write_text(
        "".join(f'"{Path(obj).as_posix()}"\n' for obj in objects)
    )
    subprocess.run(
        [
            str(cxx),
            *arch,
            *lto,
            *codegen,
            "-specs=3dsx.specs",
            "-Wl,--gc-sections",
            *wraps,
            "-Wl,-Map," + str(output / "mkw-3ds.map"),
            "@" + str(objects_file),
            str(cfl),
            str(citro),
            "-L" + str(dkp / "libctru/lib"),
            "-lctru",
            "-lm",
            "-o",
            str(elf),
        ],
        check=True,
    )
    subprocess.run(
        [str(tool("3dsxtool")), str(elf), str(output / "mkw-3ds.3dsx")],
        check=True,
    )
    subprocess.run([str(arm("arm-none-eabi-size")), str(elf)], check=True)

    receipt = {
        "hardware_sdk": json.loads(
            (output / "hardware-sdk/receipt.json").read_text()
        ),
        "shader_sha256": hashlib.sha256((output / "mkw.shbin").read_bytes()).hexdigest(),
        "libctru_sha256": hashlib.sha256(
            (dkp / "libctru/lib/libctru.a").read_bytes()
        ).hexdigest(),
        "kinoko_commit": json.loads((ROOT / "vendor/sources.lock.json").read_text())["kinoko"]["upstream_commit"],
        "sha256": hashlib.sha256((output / "mkw-3ds.3dsx").read_bytes()).hexdigest(),
        "flags": flags,
        "sources": {
            source.relative_to(ROOT).as_posix(): hashlib.sha256(
                source.read_bytes()
            ).hexdigest()
            for source in sources
        },
    }
    (output / "build-receipt.json").write_text(json.dumps(receipt, indent=2) + "\n")


if __name__ == "__main__":
    main()
