from collections.abc import Mapping, MutableMapping
from dataclasses import dataclass, field


# ========================================================================
# ===                           Maps                                   ===
# ========================================================================
@dataclass(frozen=True, slots=True)
class Map[K, V]:
    data: Mapping[K, V] = field(default_factory=frozendict[K, V])


@dataclass(frozen=True, slots=True)
class MutMap[K, V](Map[K, V]):
    data: MutableMapping[K, V] = field(default_factory=dict[K, V])
