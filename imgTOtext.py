import os
import easyocr

def extract_text_from_image(image_path):
    reader = easyocr.Reader(['en'], gpu=False)
    results = reader.readtext(image_path, detail=0)
    text = "\n".join(results)

    base_name = os.path.splitext(image_path)[0]
    txt_path = f"{base_name}.txt"

    with open(txt_path, "w", encoding='utf-8') as f:
        f.write(text)

if __name__ == "__main__":
    extract_text_from_image("sample.jpeg")