"""Render an editorially approved episode using Kokoro and FFmpeg."""
import json, pathlib, subprocess, sys
import soundfile as sf
import numpy as np
from kokoro import KPipeline

def run(*args):
    subprocess.run(args, check=True)

def main():
    manifest = pathlib.Path(sys.argv[1]).resolve()
    data = json.loads(manifest.read_text())
    if not data.get("approved") or not data.get("sources"):
        raise ValueError("Editorial approval and historical sources required")
    out = pathlib.Path("output").resolve()
    out.mkdir(exist_ok=True)
    pipeline = KPipeline(lang_code="a")
    clips = []
    for i, scene in enumerate(data["scenes"]):
        if not scene.get("credit") or not scene.get("license"):
            raise ValueError("Image credit and license required")
        image = manifest.parent / scene["image"]
        audio = out / f"{i}.wav"
        chunks = [a for _, _, a in pipeline(scene["text"], voice="af_heart")]
        sf.write(audio, np.concatenate(chunks), 24000)
        clip = out / f"{i}.mp4"
        run("ffmpeg","-y","-loop","1","-i",str(image),"-i",str(audio),
            "-vf","scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,setsar=1",
            "-r","30","-c:v","libx264","-pix_fmt","yuv420p","-c:a","aac","-ar","48000","-shortest",str(clip))
        clips.append(clip)
    listing = out / "concat.txt"
    listing.write_text("\n".join("file '"+p.name+"'" for p in clips))
    run("ffmpeg","-y","-f","concat","-safe","0","-i",str(listing),"-c","copy",str(out/"episode.mp4"))
    (out/"credits.json").write_text(json.dumps({"sources":data["sources"],"images":[{k:s[k] for k in ("credit","license")} for s in data["scenes"]]},indent=2))

if __name__ == "__main__":
    main()
