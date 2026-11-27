import torch
from PIL import Image
from transformers import (
    BlipProcessor,
    BlipForConditionalGeneration
)


class VisionAnalyzer:

    def __init__(self):

        model_name = "Salesforce/blip-image-captioning-base"

        print("Loading BLIP model...")

        self.processor = BlipProcessor.from_pretrained(
            model_name
        )

        self.model = BlipForConditionalGeneration.from_pretrained(
            model_name
        )

        self.model.to("cpu")
        self.model.eval()

        print("BLIP model loaded successfully.")

    def describe_image(self, image):

        image = image.convert("RGB")

        inputs = self.processor(
            images=image,
            return_tensors="pt"
        )

        with torch.inference_mode():
            output = self.model.generate(
                **inputs,
                max_new_tokens=40
            )

        return self.processor.decode(
            output[0],
            skip_special_tokens=True
        )