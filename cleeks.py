from collections.abc import Mapping
import subprocess
from typing import Final, NamedTuple, final

from cleek import task
from jinja2 import Environment, StrictUndefined


@final
class _Arg(NamedTuple):
    param: str
    arg: str
    forward: str


_NO_ARG: Final = _Arg('', '', '')

_PATH_ARG: Final = _Arg(
    ', path: os.PathLike[str] | str',
    ', arg=str(Path(path))',
    'path',
)

_ARGS: Final[Mapping[str, _Arg]] = {
    'export-filename': _PATH_ARG,
    'file-open': _PATH_ARG,
    'select-by-id': _Arg(', id: str', ', arg=id', 'id'),
}


@final
class _Action(NamedTuple):
    name: str
    description: str | None

    @property
    def method_name(self) -> str:
        return self.name.replace('-', '_')

    @property
    def arg(self) -> _Arg:
        return _ARGS.get(self.name, _NO_ARG)


_EXCLUDE_ACTIONS: Final[frozenset[str]] = frozenset(
    (
        'revision_0d15f75042',
        'select',
    )
)

_TEMPLATE: Final = r'''
import os
from pathlib import Path
from typing import Self, final, override

@final
class Action:
    @override
    def __init__(self, name: str, arg: str | None = None) -> None:
        self.name = name
        self.arg = arg

    @override
    def __str__(self) -> str:
        parts = [self.name]
        if self.arg is not None:
            parts.append(':')
            parts.append(self.arg)
        return ''.join(parts)
{% for action in actions %}
    @classmethod
    def {{ action.method_name }}(cls{{ action.arg.param }}):
→   if action.description
        """{{ action.description }}"""
→   endif
        return cls('{{ action.name }}'{{ action.arg.arg }})
{% endfor %}

@final
class Actions:
    @override
    def __init__(self) -> None:
        self.actions: list[Action] = []

    @override
    def __str__(self) -> str:
        return ';'.join(map(str, self.actions))

    def append(self, action: Action) -> None:
        self.actions.append(action)
{% for action in actions %}
    def {{ action.method_name }}(self{{ action.arg.param }}) -> Self:
→   if action.description
        """{{ action.description }}"""
→   endif
        self.append(Action.{{ action.method_name }}({{ action.arg.forward }}))
        return self
{% endfor %}
'''.lstrip()


@task
def generate() -> None:
    actions = sorted(
        _Action(
            name,
            description if description else None,
        )
        for name, description in (
            (part.strip() for part in line.split(':', maxsplit=1))
            for line in subprocess.run(
                ('inkscape', '--action-list'),
                capture_output=True,
                check=True,
                text=True,
            )
            .stdout.strip()
            .split('\n')
        )
        if '.' not in name and name not in _EXCLUDE_ACTIONS
    )

    env = Environment(line_statement_prefix='→', undefined=StrictUndefined)
    template = env.from_string(_TEMPLATE)
    code = template.render(actions=actions)
    print(code, end='', flush=True)
