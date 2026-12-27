# Inside the Line
Start with docs/REPORT.md, then docs/OWNER_ACTIONS.md.

    python3 episodes/make_episodes.py                       # regenerate episode JSON
    cd engine && python3 build.py ../episodes/v01-float-glass.json ../out
    python3 automation/qc.py out/v01-float-glass --allow-scratch
    python3 automation/test_automation.py

Set PIPER_MODEL=/path/voice.onnx for publishable narration. Needs Python, Pillow, NumPy, FFmpeg (with flite for review cuts).
To add a video: add an entry in episodes/make_episodes.py and any new diagram in engine/visuals.py.
Tested here: rendering, QC, upload retry and duplicate logic against a fake network.
NOT tested: the GitHub workflows, Piper narration, OAuth, real YouTube calls.
