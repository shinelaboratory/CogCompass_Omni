import subprocess

INPUT_VIDEO = "C:\\Users\\PRITHVIKIRAN\\Desktop\\nova-video-inference\\data\\Session_6_combined.mp4"
OUTPUT_VIDEO = "C:\\Users\\PRITHVIKIRAN\\Desktop\\nova-video-inference\\data\\Session_6_clip.mp4"
#START_TIME = "00:00:12.5"
#END_TIME = "00:00:28.5"

def extract_video(input_file, output_file, start, end):
    """start and end are times in seconds."""
    if end <= start:
        raise ValueError("end must be greater than start")

    subprocess.run([
        "ffmpeg", "-y",
        "-i", input_file,
        "-ss", str(start),
        "-t", str(end - start),
        "-map", "0:v:0",
        "-map", "0:a:0?",
        "-c:v", "libx264",
        "-c:a", "aac",
        output_file,
    ], check=True)

# Extract from 12.5 seconds to 28.5 seconds
extract_video(INPUT_VIDEO, OUTPUT_VIDEO,1, 10)