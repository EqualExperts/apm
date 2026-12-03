# Focused pytest cases

A Python function accepts a list page size between 1 and 100 inclusive. Parameterize cases that share the same expectation and use a separate test for rejected input.

```python
import pytest

from orders import normalize_page_size


@pytest.mark.parametrize("size", [1, 20, 100])
def test_accepts_supported_page_sizes(size):
    assert normalize_page_size(size) == size


@pytest.mark.parametrize("size", [0, 101])
def test_rejects_out_of_range_page_sizes(size):
    with pytest.raises(ValueError):
        normalize_page_size(size)
```

For tests that need files, use pytest's `tmp_path` fixture to isolate each case. Cover the user-visible error contract at the API boundary in a separate test when the Python exception is translated for clients.
