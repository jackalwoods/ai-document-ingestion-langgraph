def chunk_text(text):
    paragraphs = text.split("\n\n")

    chunks = []

    for para in paragraphs:
        para = para.strip()

        if len(para) < 80:
            continue

        # 🔥 NEW: split by sentences if paragraph too large
        if len(para) > 800:
            sentences = para.split(". ")

            temp = ""
            for sent in sentences:
                temp += sent + ". "
                if len(temp) > 400:
                    chunks.append(temp.strip())
                    temp = ""

            if temp:
                chunks.append(temp.strip())
        else:
            chunks.append(para)

    return {"chunks": chunks}