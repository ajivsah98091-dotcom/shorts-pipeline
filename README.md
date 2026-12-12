# shorts-pipeline

Production kit for two faceless Shorts channels, **10,000 Futures** and **US vs Europe**.
It moved here from a paid cloud sandbox, and renders now run free on GitHub Actions.

| Folder | What it holds |
|---|---|
| `kit/` | Scripts (QA gates, mix, end card, words), rules (`FORMAT.md`), ledgers, topic queue, video log, sound and brand assets, one text folder per episode |
| `hf/` | HyperFrames templates and projects: `usvseu_list` (US vs EU list format, S31 + S32 papercraft), `usvseu_motion` (fallback), `motion_mortgage` / `roommate_1123` (10KF motion), `mortgage` (10KF fallback) |
| `jobs/` | One bash script per run: `jobs/<id>.sh`. Pushing it starts a render. The runner writes `jobs/<id>.log`, `.status` and `.urls` back |
| `ci/` | Runner setup (`setup.sh`, `run_jobs.sh`) and the waiting helper for the session (`wait.sh`) |

## How a run works

1. The daily Claude autopilot writes the episode files (`kit/<episode>/script.txt`, `hf/<project>/build.py` ...) and a job script `jobs/<id>.sh`, then commits and pushes.
2. `.github/workflows/run.yml` starts on a free `ubuntu-latest` runner.
   - It links `/home/user/kit`, `/home/user/hf`, `~/kit` and `~/hf` to this repo, so every kit command works exactly as it did in the sandbox.
   - It installs ffmpeg, ImageMagick, faster-whisper and HyperFrames (all cached), then runs the job script from `/home/user`.
3. Every file the job lists in `$PUBLISH` is uploaded to the GitHub Release `<id>`.
   - The public download URL goes into `jobs/<id>.urls`; vidIQ takes it as the video URL.
   - `*.mp4` files are never committed to git.
4. The runner commits all new text, images and voice files in `kit/`, `hf/` and `jobs/` back to `main`.
5. The session runs `bash ci/wait.sh <id>`, which waits for this push's `jobs/<id>.status`, pulls, and prints the URLs and the log tail.

## Job script environment

| Variable | Meaning |
|---|---|
| `JOB` | The job id |
| `REPO` | Repository root on the runner |
| `PUBLISH` | File that collects the paths to publish: `echo kit/usvseu_39/final.mp4 >> "$PUBLISH"` |

The working directory is `/home/user` (same as the old sandbox). The job may download inputs with `curl`, for example a voice take from an ElevenLabs result URL; the runner has normal internet access.

## Rules

- **No secrets** go in this public repo: no tokens, passwords or `.env` files.
- **Voice:** one ElevenLabs take per video, never edited for speed or pauses (see `kit/FORMAT.md`).
- **Releases:** renders in Releases are public by URL. That is intended, because vidIQ needs a public URL to post them.
