import os
import pytest
from core.qr_encoder import generate_qr


def test_generate_qr_success(tmp_path):
    """Test that a QR code is generated successfully."""

    data = "Hello! This is an encoder test."
    output_file = tmp_path / "test_encoder.png"

    result = generate_qr(data, str(output_file))

    assert result == str(output_file)
    assert os.path.isfile(output_file)


def test_generate_qr_url(tmp_path):
    """Test QR generation with a URL."""

    data = "https://www.google.com"
    output_file = tmp_path / "google_qr.png"

    generate_qr(data, str(output_file))

    assert os.path.isfile(output_file)


def test_generate_qr_long_text(tmp_path):
    """Test QR generation with longer text."""

    data = (
        "This is a longer piece of text used to verify that the QR encoder "
        "can handle more than a short sentence without any problem."
    )

    output_file = tmp_path / "long_text_qr.png"

    generate_qr(data, str(output_file))

    assert os.path.isfile(output_file)


def test_generate_qr_empty_data(tmp_path):
    """Test that empty input raises ValueError."""

    output_file = tmp_path / "empty_qr.png"

    with pytest.raises(ValueError, match="QR data cannot be empty"):
        generate_qr("", str(output_file))


def test_generate_qr_whitespace_data(tmp_path):
    """Test that whitespace-only input raises ValueError."""

    output_file = tmp_path / "whitespace_qr.png"

    with pytest.raises(ValueError, match="QR data cannot be empty"):
        generate_qr("   ", str(output_file))


def test_generate_qr_error_correction_levels(tmp_path):
    """Test all supported QR error correction levels."""

    data = "Testing QR error correction levels."

    levels = ["L", "M", "Q", "H"]

    for level in levels:
        output_file = tmp_path / f"qr_{level}.png"

        result = generate_qr(
            data,
            str(output_file),
            level
        )

        assert result == str(output_file)
        assert os.path.isfile(output_file)


def test_generate_qr_invalid_error_correction(tmp_path):
    """Test that an invalid error correction level is rejected."""

    output_file = tmp_path / "invalid_level.png"

    with pytest.raises(
        ValueError,
        match="Invalid error correction level"
    ):
        generate_qr(
            "Test QR",
            str(output_file),
            "X"
        )