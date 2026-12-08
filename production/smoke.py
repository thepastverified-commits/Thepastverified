import pathlib, json, subprocess
p=pathlib.Path("episodes")
p.mkdir(exist_ok=True)
subprocess.run(["ffmpeg","-y","-f","lavfi","-i","color=c=black:s=1080x1920","-frames:v","1","-threads","1",str(p/"test.png")],check=True)
(p/"smoke.json").write_text(json.dumps({"approved":True,"sources":["Synthetic engineering test; not historical content"],"scenes":[{"image":"test.png","text":"This is a technical test of the historical video production pipeline.","credit":"Generated test frame","license":"Original test asset"}]}))
