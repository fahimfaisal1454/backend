from io import BytesIO
from PIL import Image
from django.core.files.base import ContentFile



def compress_image(uploaded_image, max_size_kb=500, format="JPEG", quality=60):
    if not uploaded_image:
        return None

    img = Image.open(uploaded_image)

    if img.mode != 'RGB':
        img = img.convert('RGB')

    buffer = BytesIO()
    img.save(buffer, format=format, quality=quality, optimize=True)
    size_kb = buffer.tell() / 1024

    # If image is still too big, reduce quality further
    while size_kb > max_size_kb and quality > 10:
        buffer = BytesIO()
        quality -= 5
        img.save(buffer, format=format, quality=quality, optimize=True)
        size_kb = buffer.tell() / 1024

    return ContentFile(buffer.getvalue(), name=uploaded_image.name)