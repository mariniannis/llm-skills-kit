from utils import average

def test_average_empty():
    assert average([]) == 0.0

def test_average_values():
    assert average([1, 2, 3]) == 2
