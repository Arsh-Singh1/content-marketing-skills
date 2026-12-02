#!/usr/bin/env python3
"""
render.py - turn an HTML page into an MP4 reel or a PNG image. Used by ai-reel-generator and youtube-thumbnails.

  python3 render.py video reel.html reel.mp4 --seconds 20 [--fps 30] [--size 1080x1920] [--audio voice.mp3]
  python3 render.py image thumb.html thumb.png [--size 1280x720]

Only render HTML that you or your agent wrote. The page can load files from its own folder and https:// fonts and
images, nothing else on your computer.

For video, the page must define  window.seek = function (t) { ... }  that draws the frame for time t (seconds).
The renderer calls seek(t) for every frame and screenshots it, so the video is frame-perfect and never drops frames,
however slow your computer is. Use no CSS animations or timers: everything is driven by seek(t).

Needs (free, once):
  pip install playwright && python3 -m playwright install chromium
  ffmpeg (video only): Mac 'brew install ffmpeg', Windows 'winget install Gyan.FFmpeg', Linux 'sudo apt install ffmpeg'
"""
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys


class RenderError(Exception):
    pass


def arg_value(args, flag, default):
    if flag in args:
        i = args.index(flag)
        if i + 1 >= len(args):
            raise RenderError(f"{flag} needs a value, e.g. {flag} {default}")
        val = args[i + 1]
        del args[i:i + 2]
        return val
    return default


def size(s):
    m = re.match(r"^(\d{2,4})x(\d{2,4})$", s)
    if not m:
        raise RenderError("--size must look like 1080x1920")
    w, h = int(m.group(1)), int(m.group(2))
    if not (16 <= w <= 4096 and 16 <= h <= 4096) or w % 2 or h % 2:
        raise RenderError("--size must be even numbers between 16 and 4096, like 1080x1920.")
    return w, h


def browser():
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        raise RenderError("This needs Playwright (free). Install it once: pip install playwright && python3 -m playwright install chromium")
    return sync_playwright


def open_page(p, html, w, h):
    if not os.path.isfile(html):
        raise RenderError(f"No file at {html}.")
    try:
        b = p.chromium.launch()
    except Exception:
        raise RenderError("Chromium isn't installed for Playwright. Run once: python3 -m playwright install chromium")
    page = b.new_page(viewport={"width": w, "height": h}, device_scale_factor=1)
    page.set_default_timeout(30000)
    folder = pathlib.Path(html).resolve().parent.as_uri() + "/"

    def guard(route):  # the page may load files from its own folder, web fonts and images; never other local files
        u = route.request.url
        if u.startswith(folder) or u.startswith("data:") or u.startswith("https://"):
            route.continue_()
        else:
            route.abort()
    page.route("**/*", guard)
    try:
        page.goto(pathlib.Path(html).resolve().as_uri(), wait_until="load")
        page.evaluate("document.fonts ? document.fonts.ready.then(() => true) : true")
    except Exception as e:
        b.close()
        raise RenderError(f"The page didn't load ({str(e).splitlines()[0][:150]}). Open it in a browser to check it.")
    return b, page


def seek(page, t):
    try:
        page.evaluate("t => Promise.race([Promise.resolve(window.seek(t)), "
                      "new Promise((_, no) => setTimeout(() => no(new Error('seek took over 10 s')), 10000))])", t)
    except Exception as e:
        raise RenderError(f"window.seek({t:.2f}) failed: {str(e).splitlines()[0][:200]}")


def image(html, png, w, h):
    with browser()() as p:
        b, page = open_page(p, html, w, h)
        if page.evaluate("typeof window.seek === 'function'"):
            seek(page, 0)
        page.screenshot(path=png, clip={"x": 0, "y": 0, "width": w, "height": h})
        b.close()
    return {"image": png, "size": f"{w}x{h}"}


def video(html, mp4, w, h, seconds, fps, audio):
    if not shutil.which("ffmpeg"):
        raise RenderError("Video needs ffmpeg (free). Mac 'brew install ffmpeg', Windows 'winget install Gyan.FFmpeg', Linux 'sudo apt install ffmpeg'.")
    if audio and not os.path.isfile(audio):
        raise RenderError(f"No audio file at {audio}.")
    frames = int(round(seconds * fps))
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(fps), "-i", "-"]
    if audio:
        cmd += ["-i", audio, "-map", "0:v", "-map", "1:a", "-c:a", "aac", "-b:a", "192k", "-shortest"]
    cmd += ["-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-movflags", "+faststart", mp4]
    with browser()() as p:
        b, page = open_page(p, html, w, h)
        if not page.evaluate("typeof window.seek === 'function'"):
            b.close()
            raise RenderError("The page has no window.seek(t) function. Add one that draws the frame for time t in seconds.")
        ff = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE)
        try:
            for i in range(frames):
                seek(page, i / fps)
                try:
                    ff.stdin.write(page.screenshot(type="png", clip={"x": 0, "y": 0, "width": w, "height": h}))
                except BrokenPipeError:
                    raise RenderError("ffmpeg stopped: " + ff.stderr.read().decode()[-300:])
            ff.stdin.close()
            err = ff.stderr.read().decode()
            if ff.wait() != 0:
                raise RenderError("ffmpeg failed: " + err[-300:])
        finally:
            if ff.poll() is None:
                ff.kill()
                ff.wait()
            b.close()
    return {"video": mp4, "size": f"{w}x{h}", "seconds": seconds, "fps": fps, "frames": frames, "audio": bool(audio)}


def main():
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help"):
        print(__doc__)
        return
    cmd = args[0]
    if cmd == "image":
        w, h = size(arg_value(args, "--size", "1280x720"))
        if len(args) < 3:
            raise RenderError("Usage: render.py image page.html out.png")
        print(json.dumps(image(args[1], args[2], w, h)))
    elif cmd == "video":
        w, h = size(arg_value(args, "--size", "1080x1920"))
        fps_s = arg_value(args, "--fps", "30")
        sec_s = arg_value(args, "--seconds", None)
        audio = arg_value(args, "--audio", None)
        if len(args) < 3 or not sec_s:
            raise RenderError("Usage: render.py video page.html out.mp4 --seconds 20")
        try:
            fps, seconds = int(fps_s), float(sec_s)
        except ValueError:
            raise RenderError("--fps and --seconds must be numbers.")
        if not (1 <= fps <= 60 and 0 < seconds <= 180):
            raise RenderError("--fps must be 1 to 60 and --seconds up to 180.")
        print(json.dumps(video(args[1], args[2], w, h, seconds, fps, audio)))
    else:
        raise RenderError(f"Unknown command '{cmd}'. Use video or image.")


if __name__ == "__main__":
    try:
        main()
    except RenderError as e:
        print(json.dumps({"error": str(e)}))
        sys.exit(1)
    except KeyboardInterrupt:
        sys.exit(130)
