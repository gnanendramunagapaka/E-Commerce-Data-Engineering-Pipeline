
from pathlib import Path

import pytest

from src.extract import extract_csv, extract_all, RAW_DATA_DIR, DATASET_FILES


def test_raw_data_directory_exists():
    assert RAW_DATA_DIR.exists()
    assert RAW_DATA_DIR.is_dir()


@pytest.mark.parametrize(
    "dataset_name",
    list(DATASET_FILES.keys())
)
def test_extract_csv_returns_dataframe(dataset_name):
    filename = DATASET_FILES[dataset_name]

    dataframe = extract_csv(dataset_name, filename)

    assert not dataframe.empty
    assert len(dataframe.columns) > 0


def test_extract_all_returns_six_datasets():
    data = extract_all()

    assert len(data) == 6

    for dataset_name, dataframe in data.items():
        assert not dataframe.empty
        assert len(dataframe) > 0
