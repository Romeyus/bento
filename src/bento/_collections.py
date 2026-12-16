from collections.abc import Iterator, Mapping, MutableMapping
from dataclasses import dataclass, field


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


@dataclass(frozen=True, slots=True)
class MutMap[K, V](Map[K, V]):
    data: MutableMapping[K, V] = field(default_factory=dict[K, V])
