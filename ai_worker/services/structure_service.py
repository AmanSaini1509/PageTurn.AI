import re

CHAPTER_PATTERNS = [
    r"(?i)^chapter\s+\d+",
    r"(?i)^chapter\s+[ivxlcdm]+",

    r"(?i)^prologue",

    r"(?i)^epilogue"
]

def extract_chapters(raw_text: str):
    lines = raw_text.splitlines()
    chapters = []
    current_title = "Introduction"
    current_content = []

    for line in lines:
        stripped = line.strip()
        is_chapter = False

        for pattern in CHAPTER_PATTERNS:
            if re.match(pattern, stripped):
                is_chapter = True
                break
        
        if is_chapter:
            if current_content:
                chapters.append({
                    "title": current_title,
                    "content": "\n".join(current_content)
                })

            current_title = stripped
            current_content = []

        else:
            current_content.append(stripped)

    if current_content:
        chapters.append({
            "title": current_title,
            "content": "\n".join(current_content)
        })

    return chapters
