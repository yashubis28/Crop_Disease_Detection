from fastapi import HTTPException
from PIL import Image, UnidentifiedImageError
import io
import os   

ALLOWED_IMAGE_TYPES = ["image/jpeg", "image/png", "image/gif"]
MAX_IMAGE_Dimension = 1024
def validate_image(content: bytes, file_type: str) ->dict:
    """
    Check MIME type, size, and image bytes; raise HTTP 400 when validation fails.

    Return image dimensions and size when the image is valid.
    """

     

    if not file_type or not file_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="Empty file. Please upload a valid image.")
    # check if the file type is allowed
    if file_type not in ALLOWED_IMAGE_TYPES:
        raise HTTPException(status_code=400, detail="Invalid file type. Please upload an image.")


    # ALlow only image with size lessthan 15mb
    size_in_mb = len(content) / (1024 * 1024)

    if size_in_mb > 15:
        raise HTTPException(status_code=400, detail="File size exceeds the limit of 15MB. Please upload a smaller image.")

    if not content:
        raise HTTPException(status_code=400, detail="Empty file. Please upload a valid image.")

    try:
        with Image.open(io.BytesIO(content)) as image:
            width, height = image.size
            image.verify()
    except (UnidentifiedImageError, OSError, Image.DecompressionBombError) as exc:
        raise HTTPException(
            status_code=400,
            detail="Invalid image content. Please upload a valid image.",
        ) from exc

    return {
        "is_valid": True,
        "message": "Image is valid.",
        "width": width,
        "height": height,
        "size_in_mb": size_in_mb
    }

def resize_image(content:bytes)-> bytes:
    """
    Limit the image's longest side to 1024 pixels without changing its aspect ratio.

    Return the original bytes when no resizing is needed, otherwise return the
    resized image encoded in its original format.
    """
    # open an image from binary data stored in memory- >BytesIO creates an in-memory binary file.- >It converts the bytes into a file-like object.- >It behaves like a file but doesn't create a physical file on disk.
    # Image.open() ->PIL Opens and reads an image from the file-like object. 
    image = Image.open(io.BytesIO(content))


    width,height= image.size
    if width <= MAX_IMAGE_Dimension and height <=MAX_IMAGE_Dimension:
        return content
    if width > height:
        new_width = MAX_IMAGE_Dimension
        new_height = int((new_width / width) * height)
    else:
        new_height = MAX_IMAGE_Dimension
        new_width = int((new_height / height) * width)

    resized_image = image.resize((new_width, new_height), Image.Resampling.LANCZOS)
    # Save the resized image to a BytesIO object
    output = io.BytesIO()
    resized_image.save(output, format=image.format)
    return output.getvalue()

    # save the resized image to a BytesIO object
def save_resized_image(resized_content: bytes, upload_path: str,filename: str) -> str:
     """
     Create the upload directory if needed and write the image bytes to disk.

     Return the path used to save the image.
     """
     os.makedirs(upload_path, exist_ok=True)
     file_path = os.path.join(upload_path, filename)
     with open(file_path, "wb") as f:
         f.write(resized_content)
     return file_path   