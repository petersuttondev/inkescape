# inkescape

Build a chain of Inkscape actions easily:

```python-repl
>>> import subprocess
>>> from inkescape import Actions
>>> actions = (
...     Actions()
...     .file_open('assets/logo.svg')
...     .select_by_id('favicon-background')
...     .select_by_id('window')
...     .selection_hide()
...     .select_clear()
...     .export_filename('-')
...     .export_plain_svg()
...     .export_text_to_path()
...     .export_do()
... )
>>> print(actions)
file-open:assets/logo.svg;select-by-id:favicon-background;select-by-id:window;selection-hide;select-clear;export-filename:-;export-plain-svg;export-text-to-path;export-do
>>> subprocess.run(
...     ('inkscape', '--batch-process', f'--actions={actions}'),
...     check=True,
... )
Inkscape performs actions
```
