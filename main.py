import numpy as np
import tensorflow as tf
import tensorflow_hub as hub
from PIL import Image

# Function to load an image
def load_image(image_path, max_dim=512):
    img = tf.io.read_file(image_path)
    img = tf.image.decode_image(img, channels=3)
    img = tf.image.convert_image_dtype(img, tf.float32)

    shape = tf.cast(tf.shape(img)[:-1], tf.float32)
    long_dim = max(shape)
    scale = max_dim / long_dim

    new_shape = tf.cast(shape * scale, tf.int32)

    img = tf.image.resize(img, new_shape)
    img = img[tf.newaxis, :]
    return img

# Function to convert a tensor to an image
def tensor_to_image(tensor):
    tensor = tensor*255
    tensor = np.array(tensor, dtype=np.uint8)
    if np.ndim(tensor)>3:
        assert tensor.shape[0] == 1
        tensor = tensor[0]
    return Image.fromarray(tensor)

# Synthetic data: Create dummy images using numpy
content_image_np = np.random.rand(256, 256, 3)
style_image_np = np.random.rand(256, 256, 3)

# Convert numpy arrays to PIL images and save them as temporary files
content_image_pil = Image.fromarray((content_image_np * 255).astype(np.uint8))
style_image_pil = Image.fromarray((style_image_np * 255).astype(np.uint8))

content_image_pil.save("content_image.jpg")
style_image_pil.save("style_image.jpg")

# Load the content and style images
content_image = load_image("content_image.jpg")
style_image = load_image("style_image.jpg")

# Load the style transfer model from TensorFlow Hub
hub_module = hub.load('https://tfhub.dev/google/magenta/arbitrary-image-stylization-v1-256/2')

# Perform style transfer
stylized_image = hub_module(tf.constant(content_image), tf.constant(style_image))[0]

# Convert the stylized image tensor to a PIL image
stylized_image_pil = tensor_to_image(stylized_image)

# Save the stylized image
stylized_image_pil.save("stylized_image.jpg")

print("Style transfer complete.  Result saved as stylized_image.jpg")