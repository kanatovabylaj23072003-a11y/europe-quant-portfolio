def save_txt(filename, text):
    with open(f"output/{filename}", "w") as f:
        f.write(text.strip() + "\n")

