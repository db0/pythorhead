import textwrap
from pathlib import Path
from typing import Any, TypedDict

import yaml


class Spec(TypedDict):
    format: str | None
    description: str | None
    additionalProperties: dict[str, Any] | None
    properties: dict[str, Any] | None
    anyOf: list[dict[str, list[dict[str, Any]]]] | None
    type: str | None
    enum: list[str] | None
    required: list[str] | None
    items: dict[str, str] | None


class SchemaParser:
    def __init__(self, schema_file: Path) -> None:
        self.schema_file = schema_file
        self._schema = self.load_spec(self.schema_file)
        self.components: dict[str, Spec] = {}
        self.comp_types: dict[str, str] = {}
        self._preload()

    def load_spec(self, spec: Path) -> dict[str, Any]:
        return yaml.load(spec.open(), yaml.CFullLoader)

    def _get_schema_dict(self, spec: dict[str, Any]) -> Spec:
        return {
            'format': spec.get('format'),
            'description': spec.get('description'),
            'additionalProperties': spec.get('additionalProperties'),
            'properties': spec.get('properties'),
            'anyOf': spec.get('anyOf'),
            'type': spec.get('type'),
            'enum': spec.get('enum'),
            'required': spec.get('required'),
            'items': spec.get('items'),
        }

    def is_alias(self, spec: Spec) -> bool:
        return (
            spec.get('format') is not None
            or spec.get('enum') is None
            and spec.get('properties') is None
        )

    def is_typed_dict(self, spec: Spec) -> bool:
        return spec.get('type') == 'object' and spec.get('properties') is not None

    def is_enum(self, spec: Spec) -> bool:
        return spec.get('enum') is not None

    def _preload(self) -> None:
        self.enums = set[str]()
        for name, schema in self._schema['components']['schemas'].items():
            schema = self._get_schema_dict(schema)
            for _, prop in (schema['properties'] or {}).items():
                # deref
                if '$ref' in prop:
                    prop['type'] = self.convert_type(prop.pop('$ref'))
            self.components[name] = schema
            # We want to union Literal and Enum to allow either
            # so do a pass, find the enums, and set their convert_type return to {name} | {name}_Opts
            if self.is_enum(schema):
                self.enums.add(name)

    def get_enum_type(self, type: str | None) -> str:
        if type == 'string':
            return 'str, Enum'
        return 'Enum'

    def convert_type(self, type_name: str, ref: Spec | None = None, comp: Spec | None = None) -> str:
        if type_name == 'array':
            if comp and (items := comp['items']) is not None:
                if '$ref' in items:
                    return f'list["{self.convert_type(items["$ref"])}"]'
                elif 'type' in items:
                    return f'list[{self.convert_type(items["type"])}]'
            return 'list[Any]'

        if type_name.startswith('#'):
            type_name = type_name.split('/')[-1]
            if type_name in self.enums:
                # Join Enum and Literal to allow string or Enum.value args
                return f'{type_name} | {type_name}_Opts'
            return type_name
        if type_name == 'string':
            return 'str'
        if type_name == 'boolean':
            return 'bool'
        if type_name == 'integer':
            return 'int'
        if type_name == 'object':
            return 'dict[str, Any]'
        return type_name

    def parse_alias(self, name: str, comp: Spec) -> str:
        if comp.get('anyOf'):
            union = list[str]()
            for allof in comp['anyOf'] or []:
                for type in allof['allOf']:
                    if refd := type.get("$ref"):
                        union.append(f'{self.convert_type(refd)}')
            return f'{name}: TypeAlias = "{" | ".join(union)}"'
        return f'{name}: TypeAlias = {self.convert_type(comp.get("type") or "dict[str, Any]", comp=comp)}'

    def parse_enum(self, name: str, comp: Spec) -> str:
        if comp['enum'] is None:
            return ''
        header = f'class {name}({self.get_enum_type(comp["type"])}):'
        lines = [header]
        for opt in comp['enum']:
            lines.append(f"    {opt} = '{opt}'")
        lines.append('\n')
        lines.append(f'{name}_Opts: TypeAlias = Literal[')
        for opt in comp['enum']:
            lines.append(f"    '{opt}',")
        lines.append(']')
        return '\n'.join(lines)

    def parse_typed_dict(self, name: str, comp: Spec) -> str:
        header = f'class {name}(TypedDict):'
        required_props = comp.get('required') or []
        lines = [header]
        for prop_name, prop in (comp['properties'] or {}).items():
            if 'type' not in prop:
                print(f'ERROR: {prop_name} has no type ({prop})')
            prop_type = self.convert_type(
                prop['type'],
                self.components.get(prop['type']),
                prop,
            )
            if required_props and prop_name not in required_props:
                if '"' not in prop_type:
                    prop_type = f'NotRequired["{prop_type} | None"]'
                else:
                    prop_type = f'NotRequired[{prop_type} | None]'
            lines.append(f'    {prop_name}: {prop_type}')
        return '\n'.join(lines)

    def parse_schemas(self) -> str:
        parsed = 'from __future__ import annotations\n\n'
        parsed += 'from enum import Enum\n'
        parsed += 'from typing import Any, Literal, TypeAlias, TypedDict\n\n'
        # Future compat
        # parsed += 'try:\n'
        # parsed += '    from typing import NotRequired  # type: ignore (forwards compat)\n'
        # parsed += 'except ImportError:\n'
        # parsed += '    from typing_extensions import NotRequired\n'
        parsed += 'from typing_extensions import NotRequired\n'
        parsed += '\n'

        sections = dict[str, list[str]]()
        for comp_name, comp in self.components.items():
            if self.is_typed_dict(comp):
                sections.setdefault('td', []).append(self.parse_typed_dict(comp_name, comp))
            elif self.is_enum(comp):
                sections.setdefault('en', []).append(self.parse_enum(comp_name, comp))
            elif self.is_alias(comp):
                sections.setdefault('al', []).append(self.parse_alias(comp_name, comp))

        parsed += '\n'.join(sections['al'])
        parsed += '\n\n\n'
        parsed += '\n\n\n'.join(sections['en'])
        # Special case for image post requests
        parsed += '\n\n\n' + self.get_form_image_type()
        parsed += '\n\n\n'
        parsed += '\n\n\n'.join(sections['td'])
        parsed += '\n'
        return parsed

    def get_request_kwargs(self, info: dict[str, Any]) -> str | None:
        try:
            body = info["requestBody"]["content"]
            json_schema = body.get("application/json")
            if json_schema is not None:
                return self.convert_type(json_schema["schema"]["$ref"])
            form_schema = body.get("multipart/form-data")
            if form_schema is not None:
                return 'PostImageRequest'
        except KeyError:
            return None

    def get_request_params(self, info: dict[str, Any]) -> dict[str, dict[str, str]] | None:
        try:
            params = dict[str, dict[str, str]]()
            for param in sorted(info["parameters"], key=lambda p: p.get('required', False), reverse=True):
                type_string = self.convert_type(param["schema"].get("type", param["schema"].get("$ref")))
                if "$ref" in param["schema"]:
                    if ' | ' in type_string:
                        type_string = ' | '.join([f'schemas.{t}' for t in type_string.split(" | ")])
                    else:
                        type_string = f'schemas.{type_string}'
                if not param["required"]:
                    type_string += ' | None = None'
                params[str(param["name"])] = {'type': type_string, 'doc': str(param.get('description', '...'))}
            return params or None
        except KeyError:
            return None

    def get_return_type(self, info: dict[str, Any]) -> str:
        sch = info["responses"]["200"]["content"]["application/json"]["schema"]
        if '$ref' in sch:
            type_string = self.convert_type(sch["$ref"])
            mod = 'components'if type_string in self.components and self.is_typed_dict(self.components[type_string]) else 'schemas'
            if ' | ' in type_string:
                type_string = ' | '.join([f'{mod}.{t}' for t in type_string.split(" | ")])
            else:
                type_string = f'{mod}.{type_string}'
            return type_string
        return self.convert_type(sch["type"])

    def is_multipart(self, req_info: dict[str, Any]) -> bool:
        return 'requestBody' in req_info and '' in req_info['requestBody']['content']

    def get_form_image_type(self) -> str:
        return (
            '# Special case for multipart/form bodies (not from api spec)\n'
            'class PostImageRequest(TypedDict):\n'
            '    image: bytes'
        )

    def build_method_header(self, req_info: dict[str, Any], with_components: bool = False) -> str:
        parsed = ''
        params = self.get_request_params(req_info)
        raw_params = params or {}
        if params is not None:
            params = ',\n        '.join(f'{name}: {info["type"]}' for name, info in params.items())

        kwargs = self.get_request_kwargs(req_info)
        if kwargs is not None:
            kwargs = f'        **kwargs: Unpack[schemas.{kwargs}],\n'
        if not kwargs and self.is_multipart(req_info):
            kwargs = '        **kwargs: Any,\n'

        return_type = self.get_return_type(req_info)
        if not with_components and 'components.' in return_type:
            return_type = return_type.replace('components.', 'schemas.')
        parsed += f'    def {req_info["operationId"]}(\n    '
        parsed += '    self,\n'
        if params:
            parsed += '        ' + params + ',\n'
        if kwargs:
            parsed += kwargs
        parsed += f'    ) -> {return_type}:\n'
        nl = "\n"
        if doc := req_info.get("summary"):
            doc = str(doc)
            wrapped = textwrap.wrap(doc)
            wrapped[0] = wrapped[0].replace('. ', '.\n\n', 1)
            doc = textwrap.indent(nl.join(wrapped), prefix=" " * 8).lstrip() + '\n'

            if raw_params:
                doc += '\n        Params:\n'
            for p_name, p_info in raw_params.items():
                doc += f'            {p_name}: {textwrap.indent(nl.join(textwrap.wrap(p_info["doc"])), prefix=" " * 16).lstrip()}\n'
            if return_type:
                doc += f'\n        Returns:\n            {return_type}'
            parsed += f'        """{doc}'
            if len(doc.split('\n')) > 1:
                parsed += '\n        """'
            else:
                parsed += '"""'
        else:
            parsed += '        """..."""'
        parsed += '\n\n'
        return parsed

    def build_method_body(
        self,
        method: str,
        path: str,
        req_info: dict[str, Any],
        as_async: bool = False,
        with_components: bool = False,
    ) -> str:
        path = path.lstrip('/')
        path_parts = path.split('/')
        is_api_endpoint = False
        # make api version formattable
        if path_parts[1].startswith('v'):
            is_api_endpoint = True
            path_parts[1] = '{self.version}'
        path = '/'.join(path_parts)
        parsed = ''
        if is_api_endpoint:
            parsed += f'        url = "/".join([self.url, f"{path.rstrip("/")}"])\n'
        else:
            parsed += f'        url = "/".join([self.url, "{path.rstrip("/")}"])\n'
        if (params := self.get_request_params(req_info)):
            parsed += '        params: dict[str, Any] | None = {\n'
            for p_name in params:
                parsed += f'            "{p_name}": {p_name},\n'
            parsed += '        }\n'
            parsed += '        params = {k: v for k, v in params.items() if v is not None}\n'
        has_body = 'requestBody' in req_info
        if has_body:
            parsed += '        data = {k: v for k, v in kwargs.items() if v is not None}\n'
        if as_async:
            parsed += f'        r = await self.client.{method}(url=url'
        else:
            parsed += f'        r = self.client.{method}(url=url'
        if params:
            parsed += ', params=params'
        if has_body:
            parsed += ', json=data'
        parsed += ')\n'
        parsed += '        r.raise_for_status()\n'
        rt = self.get_return_type(req_info)
        if rt.startswith('components') and with_components:
            parsed += f'        return {rt}(r.json())\n\n'
        else:
            parsed += '        return r.json()\n\n'
        return parsed

    def get_response_protocol(self) -> str:
        response_like = (
        'class ResponseLike(Protocol):\n'
        '    """Protocol that defines minimal interface for Response objects."""\n'
        '    def raise_for_status(self) -> Any: ...\n'
        '    def json(self, **kwargs: Any) -> Any: ...\n'
        )
        return response_like

    def get_client_protocol(self, as_async: bool = False) -> str:
        client_like = (
        'class ClientLike(Protocol):\n'
        '    """Protocol that defines minimal interface for Client objects."""\n'
        '    def __init__(self, *args: Any, **kwargs: Any) -> None:\n'
        '        self.headers: MutableMapping[str, str]\n'
        '        self.cookies: MutableMapping[str, str]\n\n'
        '    def get(*args: Any, **kwargs: Any) -> ResponseLike: ...\n'
        '    def put(self, *args: Any, **kwargs: Any) -> ResponseLike: ...\n'
        '    def post(self, *args: Any, **kwargs: Any) -> ResponseLike: ...\n'
        '    def patch(self, *args: Any, **kwargs: Any) -> ResponseLike: ...\n'
        '    def delete(self, *args: Any, **kwargs: Any) -> ResponseLike: ...\n'
        )
        if as_async:
            return client_like.replace('def ', 'async def ').replace('async def ', 'def ', 1)
        return client_like

    def get_lemmy_api(self) -> str:
        return (
            'T = TypeVar("T", bound=ClientLike)\n\n\n'
            'class LemmyAPI(Generic[T]):\n'
            '    def __init__(self, client: T, base_url: str | None = None, version: str | None = None) -> None:\n'
            '        self.client = client\n'
            '        self.version = version or "v4"\n\n'
            '        # Allow httpx.Client base_url to bubble either way (arg takes precedence)\n'
            '        self.base_url = base_url.rstrip("/") if base_url else str(getattr(self.client, "base_url", ""))\n'
            '        if hasattr(self.client, "base_url"):\n'
            '            setattr(self.client, "base_url", self.base_url)\n\n'
            '    @property\n'
            '    def url(self) -> str:\n'
            '        """Get the base URL of the api"""\n'
            '        return self.base_url or str(getattr(self.client, "base_url", ""))\n\n'
            '    @url.setter\n'
            '    def url(self, url: str) -> None:\n'
            '        self.base_url = url\n'
            '        # Allow passing to httpx Client objects\n'
            '        if hasattr(self.client, "base_url"):\n'
            '            setattr(self.client, "base_url", url)\n\n'
            '    @property\n'
            '    def headers(self) -> MutableMapping[str, str]:\n'
            '        """Get the base client headers (attached to every request)"""\n'
            '        return self.client.headers\n\n'
            '    @headers.setter\n'
            '    def headers(self, headers: MutableMapping[str, str]) -> None:\n'
            '        self.client.headers = headers\n\n'
            '    @property\n'
            '    def cookies(self) -> MutableMapping[str, str]:\n'
            '        """Get the base client cookies (attached to every request)"""\n'
            '        return self.client.cookies\n\n'
            '    @cookies.setter\n'
            '    def cookies(self, cookies: MutableMapping[str, str]) -> None:\n'
            '        self.client.cookies = cookies\n\n'
        )

    def parse_endpoints(self, as_async: bool = False) -> str:
        parsed = 'from __future__ import annotations\n\n'
        parsed += 'from collections.abc import MutableMapping\n'
        parsed += 'from typing import Any, Generic, Protocol, TypeVar\n\n'
        parsed += 'import components\n'
        parsed += 'import schemas\n'
        # Future compat
        # parsed += '\ntry:\n'
        # parsed += '    from typing import Unpack  # type: ignore (forwards compat)\n'
        # parsed += 'except ImportError:\n'
        # parsed += '    from typing_extensions import Unpack\n'
        parsed += 'from typing_extensions import Unpack\n'
        parsed += '\n\n'
        parsed += self.get_response_protocol()
        parsed += '\n\n'
        parsed += self.get_client_protocol(as_async=as_async)
        parsed += '\n\n'
        parsed += self.get_lemmy_api()
        for path, path_info in self._schema['paths'].items():
            for method, req_info in path_info.items():
                parsed += self.build_method_header(req_info).replace('def ', ('async ' * as_async) + 'def ')
                parsed += self.build_method_body(method, path, req_info, as_async=as_async)
        return parsed[:-1]  # remove last newline

    def parse_exceptions(self) -> str:
        ...


def main():
    # TODO: Pull open api spec from a trusted source and allow building for multiple api versions
    here = Path(__file__).parent
    spec_path = here / 'api_spec/main/openapi.yaml'
    parser = SchemaParser(spec_path)
    types_file = here / 'schemas.py'
    endpoint_file = here / 'endpoints.py'
    async_endpoints_file = here / 'async_endpoints.py'
    types_file.write_text(parser.parse_schemas())
    endpoint_file.write_text(parser.parse_endpoints(as_async=False))
    async_endpoints_file.write_text(parser.parse_endpoints(as_async=True))


if __name__ == '__main__':
    main()
