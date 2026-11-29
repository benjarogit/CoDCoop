#!/usr/bin/env python3
"""Generate the Co-op menu overlays from installed base campaign archives."""
import argparse
from pathlib import Path
import sys
import zipfile

# The build scripts invoke this tool with Python isolated mode.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_campaign_patch import transform_menu


def build(game, folder, sources):
    main_dir = game / folder
    source = next((main_dir / name for name in sources if (main_dir / name).is_file()), None)
    if source is None:
        print(f'Skipped {folder}: no original menu archive.')
        return
    with zipfile.ZipFile(source) as archive:
        menu = transform_menu(archive.read('ui/main.menu'))

    output = main_dir / 'pakz_coop.pk3'
    entry = zipfile.ZipInfo('ui/main.menu', (2000, 1, 1, 0, 0, 0))
    entry.create_system = 3
    entry.compress_type = zipfile.ZIP_DEFLATED
    entry.external_attr = 0o100644 << 16
    with zipfile.ZipFile(output, 'w', zipfile.ZIP_DEFLATED) as archive:
        archive.writestr(entry, menu)
    print('ok:', output)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Regenerate the CoD and UO Coop menu packages')
    parser.add_argument('--game', type=Path, default=Path(__file__).resolve().parents[1] / 'game',
                        help='staging game folder with original language archives')
    args = parser.parse_args()
    build(args.game, 'Main', ('localized_spanish_pak0.pk3', 'localized_english_pak0.pk3'))
    build(args.game, 'uo', ('localized_spanish_pakuo00.pk3', 'localized_english_pakuo00.pk3'))
