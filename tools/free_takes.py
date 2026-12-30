#!/usr/bin/env python3
"""Free voice, no key needed: Kokoro speaks every line of a script on this machine and Parakeet times the words.
    bash .claude/kit/setup.sh --voice        (once per machine, about 1 GB)
    .claude/kit/.venv/bin/python tools/free_takes.py videos/<name>/script.json <takes folder>
In script.json give a Kokoro voice per speaker: "free_voices": {"narrator": "am_michael"} (also am_adam, af_heart, bf_emma, bm_george ...). Then: tools/voice_build.py"""
import json, os, pathlib, shutil, sys, tempfile
KIT = pathlib.Path(__file__).resolve().parent.parent / ".claude/kit"; sys.path.insert(0, str(KIT))
import espeakng_loader, soundfile as sf
from kokoro_onnx import EspeakConfig, Kokoro
import words as W
spec = json.load(open(sys.argv[1])); out = pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True); data = espeakng_loader.get_data_path()
if len(data) > 100:  # espeak fails on long paths
    short = os.path.join(tempfile.gettempdir(), "kokoro-espeak-ng-data")
    if not os.path.exists(os.path.join(short, "phontab")): shutil.copytree(data, short, dirs_exist_ok=True)
    data = short
k = Kokoro(str(KIT / "models/kokoro-v1.0.onnx"), str(KIT / "models/voices-v1.0.bin"), espeak_config=EspeakConfig(lib_path=espeakng_loader.get_library_path(), data_path=data)); words = {}
for i, (who, _, text) in enumerate(spec["lines"]):
    a, sr = k.create(text, voice=spec.get("free_voices", {}).get(who, "am_michael"), speed=spec.get("speed", {}).get(who, 1.1), lang="en-us"); f = f"t0_{i:02d}.wav"; sf.write(out / f, a, sr)
    words[f] = [[w["w"], w["s"], w["e"]] for w in W.timings(str(out / f), text)]; print(f, f"{len(a) / sr:.1f} s", text, flush=True)
(out / "words.json").write_text(json.dumps(words))
