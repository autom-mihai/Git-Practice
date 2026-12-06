import pytest
from Checks import check_limits

LIMITS = {"Temperature": (0.0, 60.0)}

@pytest.mark.parametrize("temp, expected", [
    (25.0, []),
    (60.0, []),               # exactly on the limit is OK
    (60.1, ["Temperature"]),
    (-1.0, ["Temperature"]),
])
def test_check_limits(temp, expected):
    assert check_limits({"Temperature": temp}, LIMITS) == expected
    print(f"Tested temp={temp}, expected={expected}")   

