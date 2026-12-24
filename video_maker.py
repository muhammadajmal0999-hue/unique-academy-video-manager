
import os
import subprocess
from PIL import Image, ImageDraw, ImageFont

WIDTH, HEIGHT = 1080, 1920
OUTPUT = "unique_academy_test.mp4"

def make_video():
    image = Image.new("RGB", (WIDTH, HEIGHT), "#101C38")
    draw = ImageDraw.Draw(image)

    font_path = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    title_font = ImageFont.truetype(font_path, 100)
    body_font = ImageFont.truetype(font_path, 58)
    small_font = ImageFont.truetype(font_path, 42)

    draw.rounded_rectangle(
        (65, 100, 1015, 1820),
        radius=55,
        outline="#42D6C5",
        width=8
    )

    draw.text((110, 220), "UNIQUE ACADEMY",
              font=title_font, fill="#42D6C5")

    draw.text((110, 650), "LEARN", font=title_font, fill="white")
    draw.text((110, 790), "UNDERSTAND", font=title_font, fill="white")
    draw.text((110, 930), "SUCCEED", font=title_font, fill="#42D6C5")

    draw.text((110, 1200), "Quality Education",
              font=body_font, fill="white")
    draw.text((110, 1290), "For Every Student",
              font=body_font, fill="white")

    draw.text((110, 1510), "Follow us for more lessons",
              font=small_font, fill="#42D6C5")
    draw.text((110, 1610), "WhatsApp: +923211054084",
              font=small_font, fill="white")

    image.save("video_frame.png")

    subprocess.run([
        "ffmpeg", "-y",
        "-loop", "1",
        "-i", "video_frame.png",
        "-t", "15",
        "-vf", "scale=1080:1920,format=yuv420p",
        "-r", "30",
        "-c:v", "libx264",
        "-pix_fmt", "yuv420p",
        OUTPUT
    ], check=True)

    print("VIDEO CREATED:", OUTPUT)

if __name__ == "__main__":
    make_video()
