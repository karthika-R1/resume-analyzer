import os 
import tiktoken 
import pymupdf


def read(path):
    if path.lower().endswith(".pdf"):
        doc = pymupdf.open(path)
        rawtxt = ""
        for page in doc:
            rawtxt += page.get_text() + "\n"
        doc.close()

        if rawtxt.strip() == "":
            raise ValueError("Empty or scanned PDF: No text found.")

    elif path.endswith(".txt"):
        with open(path, "r", encoding="utf-8") as file:
            rawtxt = file.read()

        if rawtxt.strip() == "":
            raise ValueError("Empty text file.")

    else:
        raise ValueError("Unsupported file.")

    clean = []
    for line in rawtxt.splitlines():
        line = line.strip()  

        if line == "":
            continue

        if line.isdigit() or line.lower().startswith("page "):
            continue

        line = " ".join(line.split())
        clean.append(line)

    return "\n".join(clean)
tokenizer = tiktoken.get_encoding("cl100k_base")
folder = "sample"

for filename in sorted(os.listdir(folder)):
    file_path = os.path.join(folder, filename)

    try:
        text = read(file_path)
        char_count = len(text)
        token_count = len(tokenizer.encode(text))
        print(f"{filename} -> Characters: {char_count}, Tokens: {token_count}")

    except ValueError as error:
        print(f"{filename} -> ERROR: {error}")

