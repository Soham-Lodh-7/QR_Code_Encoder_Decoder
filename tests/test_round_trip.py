import os
from core.qr_encoder import generate_qr
from core.qr_decoder import decode_qr


def test_encode_decode_round_trip():

    original_data = "Hello! This is my QR Code Project."

    qr_path = "generated_qr/test_round_trip.png"

    # Encode
    generate_qr(original_data, qr_path)

    # Decode
    decoded_data, message = decode_qr(qr_path)

    # Verify
    assert message == "QR code decoded successfully."
    assert decoded_data == original_data

    # Clean up generated test file
    if os.path.exists(qr_path):
        os.remove(qr_path)