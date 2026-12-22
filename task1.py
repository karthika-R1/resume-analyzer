import os 
import tiktoken 
import pymupdf


def read_resume(path):
    if path.lower().endswith(".pdf"):
        doc = pymupdf.open(path)
        raw_text = ""
        for page in doc:
            raw_text += page.get_text() + "\n"
        doc.close()

        if raw_text.strip() == "":
            raise ValueError("Empty or scanned PDF: No text found.")

    elif path.endswith(".txt"):
        with open(path, "r", encoding="utf-8") as file:
            raw_text = file.read()

        if raw_text.strip() == "":
            raise ValueError("Empty text file.")

    else:
        raise ValueError("Unsupported file. Please use .pdf or .txt")

    clean_lines = []
    for line in raw_text.splitlines():
        line = line.strip()  

        if line == "":
            continue

        if line.isdigit() or line.lower().startswith("page "):
            continue

        line = " ".join(line.split())
        clean_lines.append(line)

    return "\n".join(clean_lines)
tokenizer = tiktoken.get_encoding("cl100k_base")
folder = "sample"

for filename in sorted(os.listdir(folder)):
    file_path = os.path.join(folder, filename)

    try:
        text = read_resume(file_path)
        char_count = len(text)
        token_count = len(tokenizer.encode(text))
        print(f"{filename} -> Characters: {char_count}, Tokens: {token_count}")

    except ValueError as error:
        print(f"{filename} -> ERROR: {error}")

