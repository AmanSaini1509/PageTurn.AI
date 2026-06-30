def get_representative_excerpts(
    chapters: list,
    chars_per_chapter: int = 3000
):
    """
    Select beginning, middle, and ending chapters
    to represent the manuscript's writing style.
    """

    if not chapters:
        return ""

    selected = []

    total = len(chapters)

    selected.extend(chapters[:2])

    middle = total // 2

    selected.extend(
        chapters[
            max(0, middle - 1):
            min(total, middle + 1)
        ]
    )

    selected.extend(chapters[-2:])

    seen_titles = set()

    unique_chapters = []

    for chapter in selected:

        title = chapter["title"]

        if title not in seen_titles:

            seen_titles.add(title)

            unique_chapters.append(chapter)

    excerpts = []

    for chapter in unique_chapters:

        excerpts.append(
            f"""
CHAPTER:
{chapter["title"]}

CONTENT:
{chapter["content"][:chars_per_chapter]}
"""
        )

    return "\n\n".join(excerpts)