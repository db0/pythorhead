class BaseComponent:
    def __repr__(self) -> str:
        for name_attr in ['name', 'display_name']:
            if name := getattr(self, name_attr, None):
                return f'{type(self).__name__}({name})'
        return str(self.__dict__)
