import time
from PIL import Image
from src.vlm import VisionAnalyzer

analyzer = VisionAnalyzer()

image = Image.open("data/sample.jpg")

start = time.perf_counter()

caption = analyzer.describe_image(image)

end = time.perf_counter()

print("\nGenerated caption:", caption)
print(f"Inference time: {end - start:.2f} seconds")