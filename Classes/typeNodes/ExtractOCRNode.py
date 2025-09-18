from settings.textTract import TextTract
import traceback


class ExtractOCRNode:
    def __init__(self, State: dict, image_path: str) -> None:
        self.State = State
        self.image_path = image_path

    def execute(self):
        try:
            textract = TextTract()
            print(self.image_path)
            response = textract.get_extracted_text(self.image_path)
            # Extraer texto concatenando todas las LINE blocks
            text_lines = []
            if "Blocks" in response:
                for block in response["Blocks"]:
                    if block.get("BlockType") == "LINE":
                        text_lines.append(block.get("Text", ""))
            text = "\n".join(text_lines)
            return {"responses": [text], "text_extracted": text}
        except Exception as e:
            print("Error en ExtractOCRNode:")
            print(traceback.format_exc())
            return {"responses": [""], "error": str(e)}
