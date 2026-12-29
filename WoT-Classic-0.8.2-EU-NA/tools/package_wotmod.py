#!/usr/bin/env python3
"""Package the Python 2.7-compiled mod into a .wotmod ZIP archive."""

from pathlib import Path
import sys
import zipfile

PROJECT_ROOT = Path(__file__).resolve().parent.parent
SOURCE_PYC = PROJECT_ROOT / 'src' / 'mod_wot_classic_082.pyc'
BUILD_DIR = PROJECT_ROOT / 'build'
MOD_ID = 'com.wotclassic.classic082'
MOD_VERSION = '0.1.0'
PACKAGE_PATH = BUILD_DIR / (MOD_ID + '_' + MOD_VERSION + '.wotmod')

META_XML = '''<?xml version="1.0" encoding="UTF-8"?>
<root>
    <id>{mod_id}</id>
    <version>{version}</version>
    <name>WoT Classic 0.8.2 EU/NA</name>
    <description>Early development build: loader and configuration test.</description>
</root>
'''.format(mod_id=MOD_ID, version=MOD_VERSION)


def main():
    if not SOURCE_PYC.is_file():
        print('ERROR: compiled file not found: ' + str(SOURCE_PYC))
        print('Compile src/mod_wot_classic_082.py with Python 2.7 first.')
        return 1

    BUILD_DIR.mkdir(parents=True, exist_ok=True)

    # .wotmod is a ZIP archive. Store files without ZIP compression.
    with zipfile.ZipFile(str(PACKAGE_PATH), 'w',
                         compression=zipfile.ZIP_STORED) as archive:
        archive.writestr('meta.xml', META_XML)
        archive.write(
            str(SOURCE_PYC),
            'res/scripts/client/gui/mods/mod_wot_classic_082.pyc'
        )

    print('Package created: ' + str(PACKAGE_PATH))
    return 0


if __name__ == '__main__':
    sys.exit(main())
