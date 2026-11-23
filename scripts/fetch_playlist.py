"""Stages 1-2: list a public YouTube playlist, save one JSON per video (metadata + timed transcript).

Usage: python scripts/fetch_playlist.py <playlist url or id> [--out data/transcripts]
Re-runs skip videos already saved. No API key, no login. Output stays local (data/ is gitignored).
"""
import argparse, json, sys, time
from pathlib import Path

import yt_dlp
from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import IpBlocked, RequestBlocked

PREFERRED = ["en", "es", "ca", "fr"]


def list_playlist(url):
    opts = {"quiet": True, "extract_flat": True, "skip_download": True}
    with yt_dlp.YoutubeDL(opts) as ydl:
        info = ydl.extract_info(url, download=False)
    return info.get("title"), [e for e in info.get("entries", []) if e]


def video_meta(vid):
    opts = {"quiet": True, "skip_download": True, "no_warnings": True}
    with yt_dlp.YoutubeDL(opts) as ydl:
        i = ydl.extract_info(f"https://www.youtube.com/watch?v={vid}", download=False)
    d = i.get("upload_date") or ""
    return {
        "id": vid,
        "title": i.get("title"),
        "channel": i.get("channel") or i.get("uploader"),
        "upload_date": f"{d[:4]}-{d[4:6]}-{d[6:]}" if len(d) == 8 else None,
        "duration_s": i.get("duration"),
        "url": f"https://www.youtube.com/watch?v={vid}",
    }


def transcript(vid):
    tl = YouTubeTranscriptApi().list(vid)
    # prefer a human-made track in a preferred language, then generated, then anything
    tracks = list(tl)
    def rank(t):
        lang = PREFERRED.index(t.language_code) if t.language_code in PREFERRED else len(PREFERRED)
        return (t.is_generated, lang)
    t = sorted(tracks, key=rank)[0]
    fetched = t.fetch()
    return {
        "caption_language": fetched.language_code,
        "auto_generated": fetched.is_generated,
        "segments": [{"start": round(s.start, 2), "duration": round(s.duration, 2), "text": s.text}
                     for s in fetched.snippets],
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("playlist")
    ap.add_argument("--out", default="data/transcripts")
    ap.add_argument("--delay", type=float, default=4, help="seconds between videos")
    a = ap.parse_args()
    url = a.playlist if a.playlist.startswith("http") else f"https://www.youtube.com/playlist?list={a.playlist}"
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)

    title, entries = list_playlist(url)
    print(f"Playlist: {title} - {len(entries)} videos", flush=True)
    saved = skipped = 0
    failures = {}
    blocked = False
    for n, e in enumerate(entries, 1):
        vid = e["id"]
        f = out / f"{vid}.json"
        if f.exists():
            skipped += 1
            continue
        try:
            rec = video_meta(vid)
            rec["playlist"] = {"id": url.split("list=")[-1], "title": title, "position": n}
            rec.update(transcript(vid))
            f.write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8")
            saved += 1
            print(f"[{n}/{len(entries)}] saved {vid} ({len(rec['segments'])} segments, "
                  f"{rec['caption_language']}, {'auto' if rec['auto_generated'] else 'manual'})", flush=True)
        except (IpBlocked, RequestBlocked):
            print(f"[{n}/{len(entries)}] BLOCKED by YouTube - stopping. Wait an hour or more, then re-run "
                  f"(saved videos are skipped).", flush=True)
            blocked = True
            break
        except Exception as ex:
            reason = type(ex).__name__
            failures.setdefault(reason, []).append(vid)
            print(f"[{n}/{len(entries)}] FAILED {vid}: {reason}", flush=True)
        time.sleep(a.delay)  # be gentle

    print(f"\nVideos found: {len(entries)} | saved now: {saved} | already on disk: {skipped}")
    for reason, ids in failures.items():
        print(f"Failed - {reason}: {len(ids)}")
    if blocked:
        print("Stopped early: YouTube blocked this connection. Re-run later to continue.")
    if not failures:
        print("Failed: 0")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
