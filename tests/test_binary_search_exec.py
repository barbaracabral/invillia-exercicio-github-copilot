# ...existing code...
from pathlib import Path
import runpy
import pytest

from binary_search.binary_search import BinarySearch

SCRIPT_PATH = Path(__file__).resolve().parent.parent / "src" / "binary_search_exec.py"

def test_script_finds_element(monkeypatch, capsys):
    monkeypatch.setattr('builtins.input', lambda prompt='': '8')
    runpy.run_path(str(SCRIPT_PATH), run_name="__main__")
    captured = capsys.readouterr()
    assert "Elemento encontrado no índice 3" in captured.out

def test_script_element_not_found(monkeypatch, capsys):
    monkeypatch.setattr('builtins.input', lambda prompt='': '7')
    runpy.run_path(str(SCRIPT_PATH), run_name="__main__")
    captured = capsys.readouterr()
    assert "Elemento não encontrado" in captured.out

def test_script_invalid_input_raises(monkeypatch):
    monkeypatch.setattr('builtins.input', lambda prompt='': 'abc')
    with pytest.raises(ValueError):
        runpy.run_path(str(SCRIPT_PATH), run_name="__main__")

def test_binarysearch_direct_behavior():
    bs = BinarySearch(sorted([5, 2, 8, 1, 9]))
    assert bs.search(8) == 3
    assert bs.search(1) == 0
    assert bs.search(9) == 4
    assert bs.search(7) == -1
# ...existing code...