from pathlib import Path
from typing import (
    TypeGuard,
    _TypedDict,  # type: ignore
    get_args,
    get_origin,
    get_type_hints,
    is_typeddict,
)

import schemas
from endpoints import LemmyAPI


def is_typed_dict(obj: object) -> TypeGuard[_TypedDict]:
    return is_typeddict(obj)


TYPED_DICTS = {
    name: obj
    for name, obj in schemas.__dict__.items()
    if is_typed_dict(obj)
}

ENDPOINTS = {
    name: obj
    for name, obj in LemmyAPI.__dict__.items()
    if callable(obj) and not name.startswith('_')
}


class ModuleBuilder:
    def __init__(self, base: str | None = None) -> None:
        self.base = base
        self.classes = TYPED_DICTS.keys()

    def generate(self) -> str:
        parsed = ''
        for cls in self.classes:
            td = TYPED_DICTS[cls]
            parsed += f'class {cls}'
            if self.base:
                parsed += f'({self.base})'
            parsed += ':\n'
            parsed += f'    def __init__(self, data: schemas.{cls}) -> None:\n'
            for arg in td.__required_keys__ | td.__optional_keys__:
                parsed += f'        self.{arg} = data.get("{arg}")\n'
            parsed += '\n\n'
        return parsed


if __name__ == '__main__':
    builder = ModuleBuilder(base='BaseComponent')
    here = Path(__file__).parent
    mod = here / 'components.py'
    imports = (
        'from __future__ import annotations\n\n'
        'import schemas\n'
        'from base import BaseComponent\n'
    )
    mod.write_text(imports + '\n\n' + builder.generate().rstrip() + '\n')
