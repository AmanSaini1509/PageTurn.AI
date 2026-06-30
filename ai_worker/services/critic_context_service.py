def get_critic_context(chapters):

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
    context = []
    for chapter in selected:

        context.append(
            f"""
TITLE:
{chapter['title']}

CONTENT:
{chapter['content'][:2000]}
"""
        )

    return "\n\n".join(context)