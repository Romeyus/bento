from typing import ClassVar
from unittest.mock import Mock

import pytest

from bento import NOTHING, Map, MutMap, Some, new_map, new_mut_map


# ========================================================================
# ===                           Maps                                   ===
# ========================================================================
class TestMap:
    DATA: ClassVar = {"one": 1, "two": 2, "three": 3}

    @pytest.fixture
    def map(self) -> Map[str, int]:
        return new_map(self.DATA)

    # =========================__bool__()====================
    def test__bool__should_return_true_if_self_contains_data(
        self, map: Map[str, int]
    ) -> None:
        assert bool(map) is True

    def test__bool__should_return_false_if_self_does_not_contain_data(self) -> None:
        data: dict[str, int] = {}
        assert bool(new_map(data)) is False

    # =========================__contains__()================
    @pytest.mark.parametrize("key", ["one", "two", "three"])
    def test__contains__should_return_true_if_key_is_in_self(
        self, map: Map[str, int], key: str
    ) -> None:
        assert (key in map) is True

    def test__contains__should_return_false_if_key_is_not_in_self(
        self, map: Map[str, int]
    ) -> None:
        assert ("four" in map) is False

    # =========================__getitem__()=================
    @pytest.mark.parametrize("key", ["one", "two", "three"])
    def test__getitem__should_return_corresponding_value_if_key_is_in_self(
        self, map: Map[str, int], key: str
    ) -> None:
        assert map[key] == self.DATA[key]

    def test__getitem__should_raise_key_error_if_key_is_not_in_self(
        self, map: Map[str, int]
    ) -> None:
        with pytest.raises(KeyError):
            map["four"]

    # =========================__iter__()====================
    def test__iter__should_return_iterator_of_keys(self, map: Map[str, int]) -> None:
        assert tuple(iter(map)) == tuple(iter(self.DATA))

    # =========================__len__()=====================
    def test__len__should_return_length(self, map: Map[str, int]) -> None:
        assert len(map) == len(self.DATA)

    # =========================get()=========================
    @pytest.mark.parametrize("key", ["one", "two", "three"])
    def test_get_should_return_some_with_corresponding_value_if_key_is_in_self(
        self, map: Map[str, int], key: str
    ) -> None:
        assert map.get(key) == Some(self.DATA[key])

    def test_get_should_return_nothing_if_key_is_not_in_self(
        self, map: Map[str, int]
    ) -> None:
        assert map.get("four") is NOTHING

    # =========================get_or()======================
    @pytest.mark.parametrize("key", ["one", "two", "three"])
    def test_get_or_should_return_corresponding_value_if_key_is_in_self(
        self, map: Map[str, int], key: str
    ) -> None:
        assert map.get_or(100, key) == self.DATA[key]

    def test_get_or_should_return_default_if_key_is_not_in_self(
        self, map: Map[str, int]
    ) -> None:
        assert map.get_or(100, "four") == 100

    # =========================get_or_else()=================
    @pytest.mark.parametrize("key", ["one", "two", "three"])
    def test_get_or_else_should_return_corresponding_value_if_key_is_in_self(
        self, map: Map[str, int], key: str
    ) -> None:
        assert map.get_or_else(lambda: 100, key) == self.DATA[key]

    @pytest.mark.parametrize("key", ["one", "two", "three"])
    def test_get_or_else_should_not_call_default_fn_if_key_is_in_self(
        self, map: Map[str, int], key: str
    ) -> None:
        default_fn = Mock()
        map.get_or_else(default_fn, key)
        default_fn.assert_not_called()

    def test_get_or_else_should_return_default_fn_result_if_key_is_not_in_self(
        self, map: Map[str, int]
    ) -> None:
        assert map.get_or_else(lambda: 100, "four") == 100

    def test_get_or_else_should_call_default_fn_once_if_key_is_not_in_self(
        self, map: Map[str, int]
    ) -> None:
        default_fn = Mock()
        map.get_or_else(default_fn, "four")
        default_fn.assert_called_once()

    # =========================items()=======================
    def test_items_should_return_iterator_of_keys_and_values(
        self, map: Map[str, int]
    ) -> None:
        assert tuple(map.items()) == tuple(self.DATA.items())

    # =========================keys()========================
    def test_keys_should_return_iterator_of_keys(self, map: Map[str, int]) -> None:
        assert tuple(map.keys()) == tuple(self.DATA.keys())

    # =========================values()======================
    def test_values_should_return_iterator_of_values(self, map: Map[str, int]) -> None:
        assert tuple(map.values()) == tuple(self.DATA.values())


class TestMutMap:
    DATA: ClassVar = TestMap.DATA

    @pytest.fixture
    def map(self) -> MutMap[str, int]:
        return new_mut_map(self.DATA)

    # =========================__delitem__()=================
    @pytest.mark.parametrize("key", ["one", "two", "three"])
    def test__delitem__should_remove_key_if_key_is_in_self(
        self, map: MutMap[str, int], key: str
    ) -> None:
        del map[key]
        assert key not in map

    def test__delitem__should_raise_key_error_if_key_is_not_in_self(
        self, map: MutMap[str, int]
    ) -> None:
        with pytest.raises(KeyError):
            del map["four"]

    # =========================__setitem__()=================
    @pytest.mark.parametrize(
        "key, value", [("one", 100), ("two", 200), ("three", 300), ("four", 400)]
    )
    def test__setitem__should_set_key_to_corresponding_value(
        self, map: MutMap[str, int], key: str, value: int
    ) -> None:
        map[key] = value
        assert map[key] == value

    # =========================clear()======================
    def test_clear_should_remove_all_items(self, map: MutMap[str, int]) -> None:
        map.clear()
        assert len(map) == 0

    # =========================pop()========================
    @pytest.mark.parametrize("key", ["one", "two", "three"])
    def test_pop_should_remove_key_if_key_is_in_self(
        self, map: MutMap[str, int], key: str
    ) -> None:
        map.pop(key)
        assert key not in map

    @pytest.mark.parametrize("key", ["one", "two", "three"])
    def test_pop_should_return_some_with_corresponding_value_if_key_is_in_self(
        self, map: MutMap[str, int], key: str
    ) -> None:
        assert map.pop(key) == Some(self.DATA[key])

    def test_pop_should_return_nothing_if_key_is_not_in_self(
        self, map: MutMap[str, int]
    ) -> None:
        assert map.pop("four") is NOTHING
