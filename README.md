# Video Research Assistant

A Claude Code skill that turns a video, short-form clip, or course lesson into a timestamped research brief. Use captions you already have, or transcribe a local media file and extract selected frames. No API keys, Notion account, or workspace integrations needed.

## What to install

| What you want to do | What you need |
| --- | --- |
| Analyze a pasted transcript or a local SRT/VTT caption file | [Claude Code](https://code.claude.com/docs/en/overview) only |
| Extract representative frames from a local video | Python 3 and [FFmpeg](https://ffmpeg.org/download.html) (both `ffmpeg` and `ffprobe` on your PATH) |
| Transcribe a local audio or video file without captions | FFmpeg and [Whisper](https://github.com/openai/whisper), with a Python version supported by Whisper and PyTorch |

For FFmpeg: on macOS with Homebrew, use `brew install ffmpeg`; on Debian/Ubuntu, use `sudo apt install ffmpeg`. On Windows, install a build from the FFmpeg download page and add its bin folder to PATH.

Whisper is optional. Create a Python virtual environment, activate it, then run `python -m pip install -U openai-whisper`. On macOS/Linux, use `python3 -m venv .venv` then `source .venv/bin/activate`; on Windows PowerShell use `py -m venv .venv` then `.\.venv\Scripts\Activate.ps1`. Start Claude Code from that terminal so it can find `whisper`. The first transcription downloads model weights; transcription itself runs locally. Start with the `base` model.

## Install the skill

1. Clone this repository or choose **Code → Download ZIP** and extract it.
2. Copy the entire inner `video-research-assistant` folder, including `SKILL.md` and `scripts/`, into `~/.claude/skills/` (Windows: `%USERPROFILE%\.claude\skills\`). To install for just one project, put that same folder in the project's `.claude/skills/` instead.
3. In Claude Code, type `/video-research-assistant` and provide a file, transcript, or permitted source. If the command doesn't appear, restart Claude Code after installing.

## Try it

- `/video-research-assistant Analyze examples/sample.srt. Focus on how the opener sets up the payoff.`
- `/video-research-assistant Analyze ./demo.mp4. Extract frames around the hook, demo and CTA.`
- `/video-research-assistant Analyze this YouTube Short for pacing.` Provide the caption text or a permitted local copy if Claude cannot access the transcript. For courses, use an export or captions you can legitimately access and process. A link alone doesn't guarantee media access.

The brief separates what the video contains from your takeaways: hook, structure, proof, call to action, visual moments, and ideas worth testing. If source timestamps or frames are missing, the brief calls that out instead of guessing.

## Privacy and permissions

Use media you're authorized to process. The helper uses local files and doesn't upload or post anything. Claude Code may send the transcript, frames, or other content you give Claude to its model service; use it only with media you're allowed to share there. Keep source media and generated research out of public repositories unless you have permission to publish them.

[Claude Code skill docs](https://code.claude.com/docs/en/skills) · [Whisper setup](https://github.com/openai/whisper#setup)
