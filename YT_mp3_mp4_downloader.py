import os
from yt_dlp import YoutubeDL

def download_mp4(url):
    ydl_opts = {
        'format': 'bestvideo+bestaudio/best',
        'merge_output_format': 'mp4',
        'outtmpl': 'downloads/%(title)s.%(ext)s',
        'noplaylist': True,
    }

    with YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

    print("\nMP4 download completed!")


def download_mp3(url):
    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': 'downloads/%(title)s.%(ext)s',
        'noplaylist': True,
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '320',
        }],
    }

    with YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

    print("\nMP3 download completed!")


def main():
    os.makedirs("downloads", exist_ok=True)
    print("[YouTube High Quality Downloader]")
    url = input("Enter YouTube URL: ").strip()

    print("\nChoose format:")
    print("1. MP4 (Video)")
    print("2. MP3 (Audio)")

    choice = input("Enter choice (1 or 2): ").strip()

    try:
        if choice == "1":
            download_mp4(url)

        elif choice == "2":
            download_mp3(url)

        else:
            print("Invalid choice!")

    except Exception as e:
        print(f"\nError: {e}")


if __name__ == "__main__":
    main()