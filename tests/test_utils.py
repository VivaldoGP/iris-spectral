from iris_spectral.utils import date_window
from datetime import datetime

def test_date_window():
    start, end = date_window(10)

    assert len(start) == 10
    assert "-" in start

    current_date = datetime.now().strftime("%Y-%m-%d")
    assert end == current_date