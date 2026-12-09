import subprocess
from pathlib import Path

INPUT_DIR = Path(r"C:\Users\PRITHVIKIRAN\Desktop\nova-video-inference\data") 

video1 = r"C:\Users\PRITHVIKIRAN\Desktop\nova-video-inference\data\Session_6_p1_trimmed.mp4"
video2 = r"C:\Users\PRITHVIKIRAN\Desktop\nova-video-inference\data\Session_6_p2_trimmed.mp4"
output = r"C:\Users\PRITHVIKIRAN\Desktop\nova-video-inference\data\Session_6_combined.mp4"

def combine_side_by_side(video1, video2, output):

    filter_graph = (
        "[0:v]setpts=PTS-STARTPTS,scale=640:360[left];"
        "[1:v]setpts=PTS-STARTPTS,scale=640:360[right];"
        "[left][right]hstack=inputs=2:shortest=1[v]"
    )

    subprocess.run(
        [
            "ffmpeg",
            "-i", video1,
            "-i", video2,
            "-filter_complex", filter_graph,
            "-map", "[v]",
            "-map", "0:a?",  # use audio from video1, if present
            "-c:v", "libx264",
            "-c:a", "aac",
            "-shortest",
            output,
        ],
        check=True,
    )




def convert_m4a_to_wav(input_dir, sample_rate=16000, channels=1):
    """Convert every .m4a under input_dir (recursively) to a .wav next to it.

    Existing .wav files are skipped. Returns (created, skipped, failed) lists of paths.
    """
    input_dir = Path(input_dir)
    created, skipped, failed = [], [], []

    for m4a in input_dir.rglob("*.m4a"):
        wav = m4a.with_suffix(".wav")
        if wav.exists():
            print(f"Skipped (exists): {wav}")
            skipped.append(wav)
            continue
        try:
            subprocess.run(
                [
                    "ffmpeg", "-y", "-i", str(m4a),
                    "-ar", str(sample_rate),
                    "-ac", str(channels),
                    str(wav),
                ],
                check=True,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            print(f"Created: {wav}")
            created.append(wav)
        except subprocess.CalledProcessError:
            print(f"Failed: {m4a}")
            failed.append(m4a)

    return created, skipped, failed


if __name__ == "__main__":
    #convert_m4a_to_wav(INPUT_DIR)
    combine_side_by_side(video1, video2, output)

    

