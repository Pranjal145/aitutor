from youtube_transcript_api import YouTubeTranscriptApi
from urllib.parse import urlparse, parse_qs
import requests


def extract_video_id(youtube_url: str) -> str:
    parsed_url = urlparse(youtube_url)

    if parsed_url.hostname in ["www.youtube.com", "youtube.com"]:
        return parse_qs(parsed_url.query)["v"][0]

    if parsed_url.hostname == "youtu.be":
        return parsed_url.path[1:]

    raise ValueError("Invalid YouTube URL")


def get_video_metadata(video_id: str) -> dict:

    url = f"https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v={video_id}&format=json"
    response = requests.get(url, timeout=5)
    response.raise_for_status()

    data = response.json()

    return {
        "source": "youtube",
        "video_id": video_id,
        "title": data.get("title"),
        "channel": data.get("author_name")
    }


def load_youtube_transcript(youtube_url: str):
    video_id = extract_video_id(youtube_url)

    ytt_api = YouTubeTranscriptApi()
    transcript = ytt_api.fetch(video_id)

    text = " ".join(snippet.text for snippet in transcript)
    metadata = get_video_metadata(video_id)

    return text, metadata
