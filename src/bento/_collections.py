from abc import ABC, abstractmethod
from collections.abc import Callable, Iterator, Mapping
from typing import override

from ._results import NOTHING, Option, Some


# ========================================================================
# ===                           Maps                                   ===
# ========================================================================
class Map[K, V](ABC):
    def __bool__(self) -> bool:
        return len(self) > 0

    @abstractmethod
    def __contains__(self, key: K) -> bool: ...

    @abstractmethod
    def __getitem__(self, key: K) -> V: ...

    @abstractmethod
    def __iter__(self) -> Iterator[K]: ...

    @abstractmethod
    def __len__(self) -> int: ...

    def get(self, key: K) -> Option[V]:
        """
        Returns:
            - `Some(t)` if `key` is in `self` (where `t` is the corresponding value), or
            - `NOTHING` if `key` is not in `self`
        """
        return Some(self[key]) if key in self else NOTHING

    def get_or(self, default: V, key: K) -> V:
        """Returns the corresponding value if `key` is in `self` otherwise returns `default`."""
        return self.get(key).unwrap_or(default)

    def get_or_else(self, default_fn: Callable[[], V], key: K) -> V:
        """Returns the corresponding value if `key` is in `self` otherwise returns the result of `default_fn`."""
        return self.get(key).unwrap_or_else(default_fn)

    def items(self) -> Iterator[tuple[K, V]]:
        for k in self:
            yield k, self[k]

    def keys(self) -> Iterator[K]:
        return iter(self)

    def values(self) -> Iterator[V]:
        for k in self:
            yield self[k]


class _Map[K, V](Map[K, V]):
    def __init__(self, data: Mapping[K, V] | None = None) -> None:
        self._data = dict(data) if data is not None else {}

    @override
    def __contains__(self, key: K) -> bool:
        return key in self._data

    @override
    def __getitem__(self, key: K) -> V:
        return self._data[key]

    @override
    def __iter__(self) -> Iterator[K]:
        return iter(self._data)

    @override
    def __len__(self) -> int:
        return len(self._data)


def new_map[K, V](data: Mapping[K, V] | None = None) -> Map[K, V]:
    return _Map[K, V](data)


class MutMap[K, V](Map[K, V], ABC):
    @abstractmethod
    def __delitem__(self, key: K) -> None: ...

    @abstractmethod
    def __setitem__(self, key: K, value: V) -> None: ...

    @abstractmethod
    def clear(self) -> None: ...

    def pop(self, key: K) -> Option[V]:
        """
        Removes the corresponding value, then returns:
            - `Some(t)` if `key` is in `self` (where `t` is the corresponding value), or
            - `NOTHING` if `key` is not in `self`
        """
        option = self.get(key)
        if isinstance(option, Some):
            del self[key]
        return option


class _MutMap[K, V](MutMap[K, V], _Map[K, V]):
    @override
    def __delitem__(self, key: K) -> None:
        del self._data[key]

    @override
    def __setitem__(self, key: K, value: V) -> None:
        self._data[key] = value

    @override
    def clear(self) -> None:
        self._data.clear()


def new_mut_map[K, V](data: Mapping[K, V] | None = None) -> MutMap[K, V]:
    return _MutMap[K, V](data)
