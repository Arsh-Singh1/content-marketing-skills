#!/usr/bin/env python3
"""
content.py - free helpers for the content-marketing-skills. No accounts, no API keys.

  python3 content.py transcript <youtube link | video or audio file> [--lang en]
  python3 content.py outliers <youtube channel link> [--shorts] [--limit 50]
  python3 content.py outliers --csv my_posts.csv
  python3 content.py reel-check <video file>
  python3 content.py count "caption text" "another"

What each one needs:
  transcript  YouTube: yt-dlp (pip install yt-dlp). Videos with no captions, and local files, also need
              Whisper (pip install openai-whisper; large download, pulls in PyTorch) and ffmpeg.
  outliers    yt-dlp for YouTube channels. For Instagram/TikTok, make a CSV with columns title,views (copy the
              numbers from the profile grid) and use --csv. Nothing else needed.
  reel-check  ffmpeg + ffprobe (Mac: brew install ffmpeg, Windows: winget install Gyan.FFmpeg, Linux: apt install ffmpeg).
  count       nothing.

Every command prints JSON, so your AI agent can read it. Temporary downloads are deleted when the command ends.
Use it for your own research. You are responsible for following each platform's terms; never republish others' videos.
"""
import csv
import glob
import io
import json
import os
import re
import shutil
import statistics
import subprocess
import sys
import tempfile
import urllib.parse


class ContentError(Exception):
    pass


def out(obj):
    print(json.dumps(obj, indent=2, ensure_ascii=False))


def arg_value(args, flag, default, example=None):
    if flag in args:
        i = args.index(flag)
        if i + 1 >= len(args):
            raise ContentError(f"{flag} needs a value, e.g. {flag} {example or default}")
        val = args[i + 1]
        del args[i:i + 2]
        return val
    return default


def arg_flag(args, flag):
    if flag in args:
        args.remove(flag)
        return True
    return False


def run(cmd, timeout=600):
    try:
        return subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        raise ContentError(f"{os.path.basename(cmd[0])} took too long. Try a shorter video or try again later.")


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def ytdlp():
    if shutil.which("yt-dlp"):
        return ["yt-dlp"]
    try:
        import yt_dlp  # noqa: F401
        return [sys.executable, "-m", "yt_dlp"]
    except ImportError:
        raise ContentError("This needs yt-dlp (free). Install it once: pip install yt-dlp  (or: brew install yt-dlp)")


def need_ffmpeg():
    if not (shutil.which("ffmpeg") and shutil.which("ffprobe")):
        raise ContentError("This needs ffmpeg (free). Install it once: Mac 'brew install ffmpeg', "
                           "Windows 'winget install Gyan.FFmpeg', Linux 'sudo apt install ffmpeg'.")


def is_url(s):
    return bool(re.match(r"^https?://", s.strip()))


def youtube_url(s):
    u = urllib.parse.urlparse(s.strip())
    host = (u.hostname or "").lower()
    if u.scheme not in ("http", "https") or not (host == "youtube.com" or host.endswith(".youtube.com") or host == "youtu.be"):
        return None
    return u


def local_file(path):
    if not os.path.isfile(path):
        raise ContentError(f"No file at {path}. Give the full path to the file.")
    return os.path.abspath(path)  # never starts with "-", so tools can't read it as an option


# ---------- transcript ----------

META = {}


def paragraphs(segs, every=30):
    paras, cur, start = [], [], None
    for sg in segs:
        if start is None:
            start = sg["start"]
        cur.append(sg["text"])
        if sg["start"] - start >= every and sg["text"].rstrip().endswith((".", "?", "!")):
            paras.append({"at": f"{int(start // 60)}:{int(start % 60):02d}", "text": " ".join(cur)})
            cur, start = [], None
    if cur:
        paras.append({"at": f"{int(start // 60)}:{int(start % 60):02d}", "text": " ".join(cur)})
    return paras

def parse_json3(path):
    segments = []
    for e in load_json(path).get("events", []):
        text = "".join(s.get("utf8", "") for s in e.get("segs", []) or []).replace("\n", " ").strip()
        if text:
            segments.append({"start": round(e.get("tStartMs", 0) / 1000, 1), "text": text})
    return segments


WHISPER_MODEL = "base"


def whisper_file(media, lang, tmp):
    if not shutil.which("whisper"):
        raise ContentError("No captions found, and Whisper isn't installed to transcribe the audio. "
                           "Install it once with: pip install openai-whisper (a large download; it also needs ffmpeg). "
                           "Or paste the transcript in.")
    need_ffmpeg()
    cmd = ["whisper", media, "--model", WHISPER_MODEL, "--output_format", "json", "--output_dir", tmp]
    if lang:
        cmd += ["--language", lang]
    p = run(cmd, timeout=3600)
    files = glob.glob(os.path.join(tmp, "*.json"))
    if p.returncode != 0 or not files:
        raise ContentError("Whisper couldn't transcribe this file. Check that it plays, or paste the transcript in.")
    return [{"start": round(s["start"], 1), "text": s["text"].strip()} for s in load_json(files[0]).get("segments", [])], "whisper"


def transcript(target, lang):
    with tempfile.TemporaryDirectory() as tmp:
        if not is_url(target):
            return whisper_file(local_file(target), lang, tmp)
        if not youtube_url(target):
            raise ContentError("Links work for YouTube only. For other videos, download your own copy and give the file path.")
        base = ytdlp()
        p = run(base + ["--skip-download", "--write-info-json", "--write-subs", "--write-auto-subs", "--sub-langs", f"{lang},{lang}-orig",
                        "--sub-format", "json3", "--no-playlist", "-o", os.path.join(tmp, "t.%(ext)s"), target], timeout=180)
        info = os.path.join(tmp, "t.info.json")
        if os.path.isfile(info):
            meta = load_json(info)
            META.update({"title": meta.get("title"), "channel": meta.get("channel"), "duration_seconds": meta.get("duration")})
        manual = os.path.join(tmp, f"t.{lang}.json3")
        orig = os.path.join(tmp, f"t.{lang}-orig.json3")
        for f in (manual, orig):  # human captions first, then the auto track
            if os.path.isfile(f):
                return parse_json3(f), "captions"
        err = (p.stderr.strip().splitlines() or [""])[-1]
        if "429" in err:
            raise ContentError("YouTube is limiting requests right now. Wait a few minutes and try again.")
        if re.search(r"private|sign in|members|unavailable", err, re.I):
            raise ContentError(f"Couldn't open this video ({err[:160]}). If you own it, give the file path instead.")
        p = run(base + ["-f", "bestaudio/best", "--max-filesize", "500M", "--no-playlist",
                        "-o", os.path.join(tmp, "a.%(ext)s"), target])
        audio = glob.glob(os.path.join(tmp, "a.*"))
        if not audio:
            msg = (p.stderr.strip().splitlines() or ["no captions and no audio"])[-1]
            raise ContentError(f"Couldn't get this video ({msg[:200]}).")
        return whisper_file(audio[0], lang, tmp)


# ---------- outliers ----------

def to_int(v):
    s = str(v or "").strip().lower()
    s = re.sub(r"\s*(views?|plays?)$", "", s).replace(" ", "")
    s = re.sub(r"^(\d+),(\d{1,2})([km])$", r"\1.\2\3", s)  # 1,2M (decimal comma) -> 1.2m
    s = s.replace(",", "")
    m = re.match(r"^(\d+(?:\.\d+)?)([km]?)$", s)
    if not m:
        return None
    return int(float(m.group(1)) * {"": 1, "k": 1_000, "m": 1_000_000}[m.group(2)])


def outliers_from_rows(rows, source, skipped=None):
    rows = [r for r in rows if isinstance(r.get("views"), int)]
    if len(rows) < 5:
        raise ContentError("Need at least 5 posts with readable view counts to find outliers."
                           + (f" Skipped: {skipped[:5]}" if skipped else ""))
    med = statistics.median(r["views"] for r in rows)
    for r in rows:
        r["x_median"] = round(r["views"] / med, 1) if med else None
    rows.sort(key=lambda r: r["views"], reverse=True)
    res = {
        "source": source,
        "posts": len(rows),
        "median_views": int(med),
        "rule": "Outlier = 3x the median or more (if none, 2x is shown instead); 5x+ is a strong signal. Compare within one account only, "
                "and ignore posts under 3 days old (they haven't finished growing).",
        "outliers": [r for r in rows if r["x_median"] and r["x_median"] >= 3]
                    or [r for r in rows if r["x_median"] and r["x_median"] >= 2],
        "all": rows,
    }
    if not med:
        res["note"] = "The median is 0 views, so outliers can't be measured. Use more posts."
    if skipped:
        res["skipped_rows"] = skipped
    return res


def outliers_csv(path):
    path = local_file(path)
    try:
        with open(path, newline="", encoding="utf-8-sig") as f:
            data = f.read()
    except UnicodeDecodeError:
        with open(path, newline="", encoding="latin-1") as f:
            data = f.read()
    try:
        dialect = csv.Sniffer().sniff(data[:4096], delimiters=",;\t")
    except csv.Error:
        dialect = csv.excel
    reader = csv.DictReader(io.StringIO(data), dialect=dialect)
    cols = {c.lower().strip(): c for c in (reader.fieldnames or [])}
    if "views" not in cols:
        raise ContentError("The CSV needs a 'views' column (and ideally 'title'). Numbers like 12.5K or 1.2M are fine.")
    rows, skipped = [], []
    for i, r in enumerate(reader, start=2):
        raw = r.get(cols["views"], "")
        n = to_int(raw)
        title = (r.get(cols["title"], "") if "title" in cols else "") or (r.get(cols["url"], "") if "url" in cols else "")
        if n is None:
            skipped.append({"line": i, "title": title, "views": raw})
            continue
        rows.append({"title": title, "url": r.get(cols["url"], "") if "url" in cols else "", "views": n})
    return outliers_from_rows(rows, os.path.basename(path), skipped)


def outliers_youtube(url, shorts, limit):
    u = youtube_url(url)
    if not u:
        raise ContentError("Give a YouTube channel link, like https://www.youtube.com/@name")
    p = re.sub(r"/(videos|shorts|streams|featured|about)/?$", "", u.path.rstrip("/"))
    tab = f"https://www.youtube.com{p}/{'shorts' if shorts else 'videos'}"
    res = run(ytdlp() + ["--flat-playlist", "--playlist-end", str(limit), "--print",
                         "%(id)s\t%(view_count)s\t%(duration)s\t%(title)s", tab], timeout=300)
    rows = []
    for line in res.stdout.splitlines():
        parts = line.split("\t", 3)
        if len(parts) == 4:
            vid, views, dur, title = parts
            rows.append({"title": title, "views": int(views) if views.isdigit() else None,
                         "seconds": int(float(dur)) if re.match(r"^[\d.]+$", dur) else None,
                         "url": f"https://www.youtube.com/{'shorts/' if shorts else 'watch?v='}{vid}"})
    if not rows:
        raise ContentError("Couldn't read that channel. Use the channel link, like https://www.youtube.com/@name")
    return outliers_from_rows(rows, tab)


# ---------- reel check ----------

def reel_check(path):
    need_ffmpeg()
    path = local_file(path)
    probe = run(["ffprobe", "-v", "error", "-show_entries",
                 "format=duration:stream=codec_type,width,height:stream_tags=rotate:stream_side_data=rotation",
                 "-of", "json", path])
    try:
        info = json.loads(probe.stdout or "{}")
    except json.JSONDecodeError:
        info = {}
    streams = info.get("streams", [])
    v = next((s for s in streams if s.get("codec_type") == "video"), None)
    dur = float(info.get("format", {}).get("duration", 0) or 0)
    if not v or dur <= 0:
        raise ContentError("This doesn't look like a video file. Check the path, or export the video again.")
    has_audio = any(s.get("codec_type") == "audio" for s in streams)
    w, h = v.get("width"), v.get("height")
    rot = 0
    try:
        rot = int(float((v.get("tags") or {}).get("rotate", 0)))
        for sd in v.get("side_data_list") or []:
            if "rotation" in sd:
                rot = int(float(sd["rotation"]))
    except (TypeError, ValueError):
        pass
    if w and h and abs(rot) % 180 == 90:
        w, h = h, w  # phones store portrait video as rotated landscape

    silences, first_sound, lufs, silent = [], None, None, False
    if has_audio:
        p = run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-af",
                 "silencedetect=noise=-35dB:d=0.35,ebur128", "-f", "null", "-"])
        starts = [float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", p.stderr)]
        ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", p.stderr)]
        for i, s in enumerate(starts):
            e = ends[i] if i < len(ends) else dur
            silences.append({"from": round(max(s, 0), 2), "to": round(e, 2), "seconds": round(e - max(s, 0), 2)})
        m = re.findall(r"I:\s+(-?[\d.]+) LUFS", p.stderr)
        lufs = float(m[-1]) if m else None
        if silences and silences[0]["from"] <= 0.05 and silences[0]["to"] >= dur - 0.05:
            silent = True
        else:
            first_sound = silences[0]["to"] if silences and silences[0]["from"] <= 0.05 else 0.0

    p = run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-vf", "select='gt(scene,0.2)',showinfo", "-f", "null", "-"])
    cuts = [round(float(t), 2) for t in re.findall(r"pts_time:([\d.]+)", p.stderr)]
    p = run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-vf", "freezedetect=n=0.003:d=1", "-f", "null", "-"])
    fs = [float(x) for x in re.findall(r"freeze_start: ([\d.]+)", p.stderr)]
    fe = [float(x) for x in re.findall(r"freeze_end: ([\d.]+)", p.stderr)]
    frozen = [round((fe[i] if i < len(fe) else dur) - a, 1) for i, a in enumerate(fs)]

    inner = [s for s in silences if s["from"] > 0.05 and s["to"] < dur - 0.05]
    trailing = next((s["seconds"] for s in silences if s["to"] >= dur - 0.05 and s["from"] > 0.05), 0)
    total_silence = round(sum(s["seconds"] for s in silences), 2)
    return {
        "file": os.path.basename(path),
        "seconds": round(dur, 1),
        "size": f"{w}x{h}" if w else None,
        "vertical_9x16": bool(w and h and abs(h / w - 16 / 9) < 0.05),
        "has_audio": has_audio,
        "silent": silent,
        "first_sound_at": first_sound,
        "loudness_lufs": lufs,
        "pauses_over_0_35s": inner,
        "longest_pause": max((s["seconds"] for s in inner), default=0),
        "trailing_silence": trailing,
        "silence_percent": round(100 * total_silence / dur, 1) if has_audio else None,
        "visual_cuts": len(cuts),
        "seconds_per_cut": round(dur / (len(cuts) + 1), 1),
        "first_visual_change_at": next((c for c in cuts if c > 0.1), None),
        "longest_static_stretch": max(frozen, default=0.0),
        "note": "Measured, not judged. first_sound_at counts any sound above -35 dB, including music. "
                "visual_cuts counts hard cuts only; longest_static_stretch is the longest time nothing on screen moves.",
    }


def main():
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help"):
        print(__doc__)
        return
    cmd, rest = args[0], args[1:]
    if cmd == "transcript":
        lang = arg_value(rest, "--lang", "en")
        if not re.match(r"^[a-zA-Z]{2,3}(-[A-Za-z]+)?$", lang):
            raise ContentError("--lang should be a language code like en, es, hi.")
        global WHISPER_MODEL
        WHISPER_MODEL = arg_value(rest, "--model", "base")
        if WHISPER_MODEL not in ("tiny", "base", "small", "medium", "large", "turbo"):
            raise ContentError("--model must be tiny, base, small, medium, large or turbo.")
        if not rest:
            raise ContentError("Give a YouTube link or a file path.")
        segs, how = transcript(rest[0], lang)
        text = " ".join(s["text"] for s in segs)
        out({"source": rest[0], **META, "method": how, "words": len(text.split()),
             "paragraphs": paragraphs(segs), "text": text, "segments": segs})
    elif cmd == "outliers":
        csv_path = arg_value(rest, "--csv", None, "my_posts.csv")
        shorts = arg_flag(rest, "--shorts")
        limit_s = arg_value(rest, "--limit", "50")
        if csv_path:
            out(outliers_csv(csv_path))
            return
        if not limit_s.isdigit() or not 5 <= int(limit_s) <= 500:
            raise ContentError("--limit must be a number from 5 to 500.")
        if not rest:
            raise ContentError("Give a YouTube channel link, or --csv file.csv for Instagram/TikTok numbers.")
        out(outliers_youtube(rest[0], shorts, int(limit_s)))
    elif cmd == "reel-check":
        if not rest:
            raise ContentError("Give the path to the video file.")
        out(reel_check(rest[0]))
    elif cmd == "count":
        out([{"text": t, "characters": len(t), "words": len(t.split())} for t in rest])
    else:
        raise ContentError(f"Unknown command '{cmd}'. Run: python3 content.py --help")


if __name__ == "__main__":
    try:
        main()
    except ContentError as e:
        print(json.dumps({"error": str(e)}, ensure_ascii=False))
        sys.exit(1)
    except KeyboardInterrupt:
        sys.exit(130)
