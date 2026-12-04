# Commands (replace paths)
KIT=<skill>/kit ; P=<project>
python3 $KIT/audio_tools.py $P/input/narration.wav --script $P/input/script.txt [--anchor IDX=SECONDS ...] --json $P/render/timing.json
python3 $KIT/render.py check --scenes $P/src/scenes.py --audio $P/input/narration.wav
python3 $KIT/render.py test  --scenes $P/src/scenes.py --work $P/render 2 8 15 30 60     # view $P/render/test_sheet.png
python3 $KIT/render.py build --scenes $P/src/scenes.py --audio $P/input/narration.wav --out $P/output/final-video.mp4 --work $P/render [--fade-out 0.3]
python3 $KIT/render.py status --work $P/render        # poll every <=120 s until state == done
python3 $KIT/verify.py $P/output/final-video.mp4 --audio $P/input/narration.wav --sheet $P/render/verify.png
