from PIL import Image
from core.qr_encoder import generate_qr
from core.qr_decoder import decode_qr


def test_decode_qr_success(tmp_path):
    """Test that a generated QR code can be decoded."""

    original_data = "Hello! This is a decoder test."

    qr_file = tmp_path / "decoder_test.png"

    # Generate QR
    generate_qr(original_data, str(qr_file))

    # Decode QR
    decoded_data, message = decode_qr(str(qr_file))

    assert message == "QR code decoded successfully."
    assert decoded_data == original_data


def test_decode_url_qr(tmp_path):
    """Test decoding a QR code containing a URL."""

    original_data = "https://www.google.com"

    qr_file = tmp_path / "url_qr.png"

    generate_qr(original_data, str(qr_file))

    decoded_data, message = decode_qr(str(qr_file))

    assert message == "QR code decoded successfully."
    assert decoded_data == original_data


def test_decode_long_text_qr(tmp_path):
    """Test decoding a QR code containing longer text."""

    original_data = (
        "This is a longer text used for testing QR code encoding "
        "and decoding functionality."
    )

    qr_file = tmp_path / "long_text_qr.png"

    generate_qr(original_data, str(qr_file))

    decoded_data, message = decode_qr(str(qr_file))

    assert message == "QR code decoded successfully."
    assert decoded_data == original_data


def test_decode_nonexistent_file():
    """Test decoding when the image file does not exist."""

    decoded_data, message = decode_qr("this_file_does_not_exist.png")

    assert decoded_data is None
    assert message == "Image file does not exist."


def test_decode_invalid_image(tmp_path):
    """Test decoding an image that contains no QR code."""

    image_file = tmp_path / "invalid_image.png"

    # Create a normal white image with no QR code.
    image = Image.new("RGB", (300, 300), "white")
    image.save(image_file)

    decoded_data, message = decode_qr(str(image_file))

    assert decoded_data is None
    assert message == "No QR code found in the image."