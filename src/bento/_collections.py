from collections.abc import Iterator, Mapping, MutableMapping
from dataclasses import dataclass, field

from ._results import NOTHING, Option, Some


# ========================================================================
# ===                           Maps                                   ===
# ========================================================================
@dataclass(frozen=True, slots=True)
class Map[K, V]:
    data: Mapping[K, V] = field(default_factory=frozendict[K, V])

    def __bool__(self) -> bool:
        return bool(self.data)

    def __contains__(self, key: K) -> bool:
        return key in self.data

    def __getitem__(self, key: K) -> V:
        return self.data[key]

    def __iter__(self) -> Iterator[K]:
        return iter(self.data)

    def __len__(self) -> int:
        return len(self.data)

    def get(self, key: K) -> Option[V]:
        """
        Returns:
            - `Some(t)` if `key` is in `self` (where `t` is the corresponding value), or
            - `NOTHING` if `key` is not in `self`
        """
        return Some(self[key]) if key in self else NOTHING


@dataclass(frozen=True, slots=True)
class MutMap[K, V](Map[K, V]):
    data: MutableMapping[K, V] = field(default_factory=dict[K, V])

    def __delitem__(self, key: K) -> None:
        del self.data[key]

    def __setitem__(self, key: K, value: V) -> None:
        self.data[key] = value
