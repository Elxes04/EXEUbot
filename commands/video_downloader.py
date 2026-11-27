import os
import asyncio
import subprocess
from telethon import TelegramClient, events
import yt_dlp as youtube_dl
from translations import translations
from urllib.parse import urlparse, parse_qs
from utils.config import config, command_pattern

def check_ffmpeg():
    """Check if ffmpeg is installed on the system"""
    try:
        subprocess.run(['ffmpeg', '-version'], capture_output=True, check=True)
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        return False


def clean_url(url: str) -> str:
    """
    Clean YouTube URLs from unnecessary parameters (&t=, &list=, &is=, etc.)
    Returns a minimal valid URL (only watch?v=VIDEO_ID).
    """
    try:
        parsed = urlparse(url)
        if "youtube.com" in parsed.netloc or "youtu.be" in parsed.netloc:
            # Handle YouTube Shorts: /shorts/VIDEO_ID
            if "/shorts/" in parsed.path:
                short_id = parsed.path.split("/shorts/")[1].split("/")[0].split("?")[0]
                return f"https://www.youtube.com/watch?v={short_id}"
            qs = parse_qs(parsed.query)
            if "v" in qs:
                # Build clean URL with only the video ID
                return f"https://www.youtube.com/watch?v={qs['v'][0]}"
            # Handle short links like https://youtu.be/VIDEO_ID
            if parsed.netloc == "youtu.be":
                video_id = parsed.path.strip('/').split("?")[0]
                return f"https://www.youtube.com/watch?v={video_id}"
        return url.strip()
    except Exception:
        return url.strip()


async def download_video(event, url):
    status_msg = None
    file_path = None
    video_title = "video"

    try:
        # Validate URL
        if not url or not url.strip():
            await event.edit(translations['error_downloading_video'].format(error="Invalid URL provided"))
            return

        # Edit the trigger message to show downloading status
        url = clean_url(url.strip())
        await event.edit(translations['video_downloading'].format(url=url))

        # Load downloader preferences from config
        downloads_dir = config.downloader_dir
        convert_to_mp4 = config.downloader_convert_to_mp4
        max_res = config.downloader_max_resolution
        keep_downloaded = config.downloader_keep_downloaded

        # Path to the cookies file
        cookies_path = os.path.join(os.path.dirname(__file__), '..', 'cookies', 'cookies.txt')
        use_cookies = os.path.exists(cookies_path) and os.path.getsize(cookies_path) > 0

        # Check if ffmpeg is available
        ffmpeg_available = await asyncio.to_thread(check_ffmpeg)

        format_selector = f"bestvideo[height<={max_res}]+bestaudio/best[height<={max_res}]/best"

        ydl_opts = {
            'outtmpl': os.path.join(downloads_dir, '%(title)s.%(ext)s'),
            'format': format_selector,
            'noplaylist': True,
            'ignoreerrors': False,
            'no_warnings': True,
            'prefer_ffmpeg': ffmpeg_available,
            'nocheckcertificate': True,
            'geo_bypass': True,
            'postprocessors': [],
        }

        # If MP4 conversion is requested and FFmpeg is available, remux/convert to MP4
        if ffmpeg_available and convert_to_mp4:
            ydl_opts['merge_output_format'] = 'mp4'
            ydl_opts['postprocessors'].append({
                'key': 'FFmpegVideoConvertor',
                'preferedformat': 'mp4',
            })

        # Add cookies only if the file exists and is not empty
        if use_cookies:
            ydl_opts['cookiefile'] = cookies_path

        with youtube_dl.YoutubeDL(ydl_opts) as ydl:
            try:
                info_dict = await asyncio.to_thread(ydl.extract_info, url, download=True)
            except Exception as e:
                await event.edit(translations['error_downloading_video'].format(error=str(e)))
                return

            if not info_dict:
                await event.edit(translations['error_downloading_video'].format(error="Unable to extract video information"))
                return

            video_title = info_dict.get('title', 'video')

            # Locate the exact downloaded file
            req_downloads = info_dict.get('requested_downloads')
            if req_downloads and isinstance(req_downloads, list) and req_downloads[0].get('filepath'):
                candidate = req_downloads[0]['filepath']
                if os.path.exists(candidate):
                    file_path = candidate

            if not file_path and info_dict.get('_filename') and os.path.exists(info_dict['_filename']):
                file_path = info_dict['_filename']

            if not file_path:
                try:
                    expected = ydl.prepare_filename(info_dict)
                    base, _ = os.path.splitext(expected)
                    for ext in ('.mp4', '.webm', '.mkv', '.avi', '.mov'):
                        if os.path.exists(base + ext):
                            file_path = base + ext
                            break
                except Exception:
                    pass

            # Fallback: search newest video file in downloads directory
            if not file_path and os.path.exists(downloads_dir):
                try:
                    candidates = [
                        os.path.join(downloads_dir, f)
                        for f in os.listdir(downloads_dir)
                        if f.endswith(('.mp4', '.webm', '.mkv', '.avi', '.mov'))
                    ]
                    if candidates:
                        file_path = max(candidates, key=os.path.getmtime)
                except Exception:
                    pass

        if file_path and os.path.exists(file_path):
            try:
                # Edit message to show sending status
                await event.edit(translations['video_sending'].format(video_title=video_title))
                is_mp4 = file_path.lower().endswith('.mp4')
                await event.client.send_file(
                    event.chat_id,
                    file_path,
                    caption=translations['video'].format(video_title=video_title),
                    supports_streaming=is_mp4
                )
                # Delete the status message once the video is sent
                await event.delete()
                if not keep_downloaded:
                    os.remove(file_path)
            except Exception as e:
                await event.edit(translations['error_downloading_video'].format(error=f"Error sending file: {str(e)}"))
        else:
            await event.edit(translations['error_downloading_video'].format(error="File not found after download"))

    except youtube_dl.utils.DownloadError as e:
        error_msg = str(e)
        if "Video unavailable" in error_msg:
            msg = translations['error_downloading_video'].format(error="Video unavailable or private")
        elif "Sign in" in error_msg:
            msg = translations['error_downloading_video'].format(error="Video requires login. Try adding valid cookies.")
        elif "This video is not available" in error_msg:
            msg = translations['error_downloading_video'].format(error="Video not available in this region")
        else:
            msg = translations['error_downloading_video'].format(error=f"Download error: {error_msg}")
        await event.edit(msg)

    except Exception as e:
        await event.edit(translations['error_downloading_video'].format(error=str(e)))


def register(client):
    @client.on(events.NewMessage(pattern=command_pattern(r"dlyt (.+)"), outgoing=True))
    async def handler(event):
        url = event.pattern_match.group(1)
        await download_video(event, url)
