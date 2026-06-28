import re


def get_video_embed(url: str) -> str:
    """
    Поддержка YouTube + Rutube
    """

    if "youtube.com" in url:

        video_id = re.search(r"v=([a-zA-Z0-9_-]+)", url)

        if video_id:
            return f"https://www.youtube.com/embed/{video_id.group(1)}"

    if "youtu.be" in url:

        video_id = url.split("/")[-1]
        return f"https://www.youtube.com/embed/{video_id}"

    if "rutube.ru" in url:

        video_id = re.search(r"video/([a-zA-Z0-9_-]+)", url)

        if video_id:
            return f"https://rutube.ru/play/embed/{video_id.group(1)}"

    return url