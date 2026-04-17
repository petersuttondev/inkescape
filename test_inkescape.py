import subprocess
from inkescape import Actions

actions = (
    Actions()
    .file_open('assets/logo.svg')
    .select_by_id('favicon-background')
    .select_by_id('window')
    .selection_hide()
    .select_clear()
    .export_filename('-')
    .export_plain_svg()
    .export_text_to_path()
    .export_do()
)

print(actions)

subprocess.run(
    ('inkscape', '--batch-process', f'--actions={actions}'),
    check=True,
)
