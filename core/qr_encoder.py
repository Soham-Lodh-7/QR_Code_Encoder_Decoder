import os
import qrcode


def generate_qr(
    data,
    filename="generated_qr/test_qr.png",
    error_correction="H"
):
    """
    Generate a QR code from the given data.

    Parameters:
        data (str): Text or URL to encode.
        filename (str): Output path for the QR image.
        error_correction (str): QR error correction level.
                            L, M, Q or H.

    Returns:
        str: Path of the generated QR image.

    Raises:
        ValueError: If the input data is empty or the
                    error correction level is invalid.
    """

    # Validate input
    if not data or not data.strip():
        raise ValueError("QR data cannot be empty.")

    # Error correction mapping
    error_correction_levels = {
        "L": qrcode.constants.ERROR_CORRECT_L,
        "M": qrcode.constants.ERROR_CORRECT_M,
        "Q": qrcode.constants.ERROR_CORRECT_Q,
        "H": qrcode.constants.ERROR_CORRECT_H
    }

    if error_correction not in error_correction_levels:
        raise ValueError(
            "Invalid error correction level. "
            "Use L, M, Q or H."
        )

    # Create output directory if it doesn't exist
    directory = os.path.dirname(filename)

    if directory:
        os.makedirs(directory, exist_ok=True)

    # Create QR code
    qr = qrcode.QRCode(
        version=1,
        error_correction=error_correction_levels[error_correction],
        box_size=10,
        border=4
    )

    # Add data
    qr.add_data(data)
    qr.make(fit=True)

    # Generate image
    image = qr.make_image(
        fill_color="black",
        back_color="white"
    )

    # Save image
    image.save(filename)

    return filename