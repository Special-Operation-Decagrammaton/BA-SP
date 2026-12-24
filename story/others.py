from pathlib import Path
from typing import Dict

from lib.helper import save_toml
from lib.scenario import build_translations

def parsing_others(scenario_groups: Dict[int, list], categorized_group_ids: set[int], output_root: Path, character_name_map: dict):
    written_files = 0
    written_lines = 0

    for group_id in sorted(scenario_groups):
        if group_id in categorized_group_ids:
            continue

        translations = build_translations(scenario_groups[group_id], group_id, character_name_map)
        if not translations:
            continue

        output_file = Path(output_root, f"{group_id}.toml")
        save_toml(output_file, translations)
        written_files += 1
        written_lines += len(translations)

    print(f"Others: wrote {written_files} files, {written_lines} lines.")
