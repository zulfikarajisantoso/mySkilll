# Audio timing without speech-to-text (what worked, and the traps)

Environment facts seen so far: no Whisper/Vosk/torch, no network, 1 CPU. Do not assume STT exists — check `python3 -c "import whisper"` once; if it is missing use this method.

1. **Probe** `python3 kit/audio_tools.py narration.wav` → duration, codec, speech segments and pauses (ffmpeg `silencedetect`, −35 dB, ≥0.3 s).
   Some TTS WAVs have a non-standard header: `scipy.io.wavfile` and `wave` fail. Always decode through ffmpeg (the kit does).
   A long leading silence (e.g. 4 s) is real: give it an establishing visual, don't start the story early.
2. **Split the script into clauses** (`. , ? ! ... : ;`) and give each an estimated syllable count (vowel groups).
3. **Align**: proportional by speech time. Without anchors it drifts by several seconds on long scripts — always add **anchors**:
   a clause you can recognise from the pauses (an isolated one-word line like "Kenapa?", a short "Jadi," before a long sentence, a 0.8–1.3 s sentence-end pause).
   `--anchor CLAUSE_INDEX=START_SECONDS` (repeat). After anchoring, each interval reports its implied syllables/second; 5–8 is normal, <3.5 or >9.5 means a wrong anchor or a script/audio mismatch.
4. **Choose scene boundaries** at the longest pauses near the aligned boundaries (sentence ends are usually 0.8–1.3 s, commas 0.3–0.8 s).
   Never fabricate "exact" timestamps: say timings are estimated from pause analysis and may be off by ≈0.5 s.
5. **Truncated / mismatched audio check** (happened once): if the last clauses get only a second or two for dozens of syllables, the WAV is cut (TTS dropped the end).
   The tool prints a TRUNCATED warning. Then: render exactly what the audio contains, end gracefully (fade-out ≤0.3 s, ≤1 s tail), do NOT write or synthesise the missing narration,
   and tell the user which sentences are missing and offer to re-sync if they send a complete WAV.
6. Video length = last scene end ≥ audio duration. Never trim or speed-change the WAV (mux uses `apad` to pad silence, never cuts).
