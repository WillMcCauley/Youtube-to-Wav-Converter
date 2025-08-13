import os
import yt_dlp

# Define output folder upfront
output_dir = "output"
os.makedirs(output_dir, exist_ok=True)

def download_youtube_as_wav(url):
    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': os.path.join(output_dir, '%(title)s.%(ext)s'),
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'wav',
        }],
        'quiet': False,
        'restrictfilenames': True,
        'noplaylist': True,
        'ignoreerrors': True
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

if __name__ == "__main__":
    # Replace this with your actual YouTube video URL
    video_url = "https://www.youtube.com/watch?v=KC0pLa8PfIo&list=RDKC0pLa8PfIo&start_radio=1"
    download_youtube_as_wav(video_url)
