def extract_title(markdown):
    if markdown.startswith('# '):
        markdown = markdown.strip(' # ')
        return markdown
    raise Exception("Invalid header or no header present")