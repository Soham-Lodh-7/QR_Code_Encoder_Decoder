import os
import cv2


def decode_qr(image_path):
    """
    Decode a QR code from an image.

    Parameters:
        image_path (str): Path to the QR image.

    Returns:
        tuple:
            decoded data
            status message
    """

    # Check whether the file exists
    if not os.path.isfile(image_path):
        return None, "Image file does not exist."

    # Read image
    image = cv2.imread(image_path)

    # Check whether OpenCV could read the image
    if image is None:
        return None, "Unable to read the image."

    # Create QR detector
    detector = cv2.QRCodeDetector()

    # Detect and decode
    data, points, _ = detector.detectAndDecode(image)

    # Check result
    if data:
        return data, "QR code decoded successfully."

    return None, "No QR code found in the image."