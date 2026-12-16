from typing import ClassVar

import pytest

from bento import Map, MutMap


# ========================================================================
# ===                           Maps                                   ===
# ========================================================================
class TestMap:
    DATA: ClassVar = {"one": 1, "two": 2, "three": 3}

    @pytest.fixture
    def map(self) -> Map[str, int]:
        return Map(self.DATA)


class TestMutMap:
    DATA: ClassVar = TestMap.DATA

    def map(self) -> MutMap[str, int]:
        return MutMap(self.DATA)
