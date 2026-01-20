import os
import shutil
from pathlib import Path

def run_renamer(source_folder, target_text, replace_text, custom_output_folder, dry_run=True):
    source_path = Path(source_folder)
    
    # Validation
    if not source_path.exists():
        yield f"[ERROR] Source folder not found: {source_folder}"
        return

    # Determine Output Path
    if custom_output_folder and custom_output_folder.strip():
        output_path = Path(custom_output_folder)
    else:
        output_path = source_path / "renamed_output"

    yield f"Scanning: {source_path}"
    
    if dry_run:
        yield "MODE: DRY RUN (Simulation only - No folders created)"
    else:
        yield "MODE: LIVE RUN (Copying files...)"
        try:
            output_path.mkdir(parents=True, exist_ok=True)
            yield f"Output Folder Checked/Created: {output_path}"
        except OSError as e:
            yield f"[ERROR] Could not create output folder: {e}"
            return

    yield "-" * 40

    count_renamed = 0
    count_total = 0

    for file_path in source_path.glob("*.svg"):
        # Skip the output folder if it's inside source
        if output_path in file_path.parents:
            continue

        count_total += 1
        old_name = file_path.name
        
        # --- Logic: Rename if match, otherwise keep original name ---
        if target_text and target_text in old_name:
            new_name = old_name.replace(target_text, replace_text)
            was_renamed = True
        else:
            new_name = old_name
            was_renamed = False

        destination_file = output_path / new_name

        # --- Dry Run Output ---
        if dry_run:
            if was_renamed:
                yield f"[DRY RUN] Rename: '{old_name}' -> '{new_name}'"
                count_renamed += 1
            # We don't spam logs with files that don't change in dry run
        
        # --- Live Run Output ---
        else:
            try:
                shutil.copy2(file_path, destination_file)
                if was_renamed:
                    yield f"[RENAMED] {new_name}"
                    count_renamed += 1
                else:
                    # Optional: Comment this out if you only want to see changed files in logs
                    # yield f"[COPIED] {new_name}" 
                    pass 
            except OSError as e:
                yield f"[ERROR] Failed to copy '{old_name}': {e}"

    yield "-" * 40
    
    if dry_run:
        yield f"Simulation finished. {count_renamed} files would be renamed."
        yield "Uncheck 'Dry Run' to apply changes."
    else:
        yield f"Success! Processed {count_total} files."
        yield f"Renamed: {count_renamed}"
        yield f"Files are located in: {output_path}"