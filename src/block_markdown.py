def markdown_to_blocks(document):
    blocks = []
    block = document.split("\n\n")
    for split in block:
        clean = split.strip()

        if clean != "":
            blocks.append(clean)
            
    return blocks