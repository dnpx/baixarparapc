import os
import sys
import yt_dlp

def download_video(url):
    """
    Downloads a YouTube video from the given URL to the user's Downloads folder using yt-dlp.
    """
    try:
        # Get the user's Downloads folder
        download_path = os.path.join(os.path.expanduser('~'), 'Downloads')

        # yt-dlp options
        ydl_opts = {
            'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',
            'outtmpl': os.path.join(download_path, '%(title)s.%(ext)s'),
            'progress_hooks': [progress_hook],
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            print(f"Downloading video from: {url}")
            ydl.download([url])
            print(f"\nSuccessfully downloaded video to '{download_path}'")

    except Exception as e:
        print(f"An error occurred: {e}")

def progress_hook(d):
    if d['status'] == 'downloading':
        sys.stdout.write(f"\rDownloading: {d['_percent_str']} of {d['_total_bytes_str']} at {d['_speed_str']} ETA {d['_eta_str']}")
        sys.stdout.flush()
    elif d['status'] == 'finished':
        sys.stdout.write("\n")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        video_url = sys.argv[1]
        download_video(video_url)
    else:
        print("Usage: python youtube_downloader.py <YOUTUBE_URL>")
