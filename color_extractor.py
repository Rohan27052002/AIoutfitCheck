import cv2
import numpy as np
from sklearn.cluster import KMeans
from PIL import Image
import io


def extract_dominant_color(image_bytes: bytes, k: int = 3) -> tuple[int, int, int]:
    """
    Extract the dominant color from image bytes using KMeans clustering.
    Returns an (R, G, B) tuple.
    """
    # Load image from bytes
    img_array = np.frombuffer(image_bytes, np.uint8)
    img = cv2.imdecode(img_array, cv2.IMREAD_COLOR)

    if img is None:
        raise ValueError("Could not decode image")

    # Convert BGR to RGB
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    # Resize for performance
    img_resized = cv2.resize(img_rgb, (100, 100))

    # Flatten pixels to (N, 3) array
    pixels = img_resized.reshape(-1, 3).astype(np.float32)

    # Remove near-white background pixels (common in clothing photos)
    mask = ~(
        (pixels[:, 0] > 230) &
        (pixels[:, 1] > 230) &
        (pixels[:, 2] > 230)
    )
    filtered_pixels = pixels[mask]

    if len(filtered_pixels) < k:
        filtered_pixels = pixels

    # KMeans clustering
    kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
    kmeans.fit(filtered_pixels)

    # Find the largest cluster
    labels = kmeans.labels_
    counts = np.bincount(labels)
    dominant_idx = np.argmax(counts)
    dominant_color = kmeans.cluster_centers_[dominant_idx]

    r, g, b = int(dominant_color[0]), int(dominant_color[1]), int(dominant_color[2])
    return (r, g, b)
