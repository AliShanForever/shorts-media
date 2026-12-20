#!/usr/bin/env python3
"""Queue finished Shorts for Ali's Zapier workflow "Post queued Shorts to YouTube".

The workflow runs every hour (on the hour), reads queue.json on each media-* branch of
AliShanForever/shorts-media, and uploads every item whose post_at fell in the past hour.

Usage (from a daily video task, after the videos are rendered and checked):
  python3 queue_push.py --series stories --items items.json [--dry-run]

items.json = list of objects, one per video, in posting order:
  {"slug": "lantern-that-ate-the-dark",          # letters, digits, hyphens
   "video": "/abs/path/final.mp4",
   "thumb": "/abs/path/cover.jpg",                 # optional; jpg/png
   "title": "The Lantern That Eats Your Fears #Shorts",
   "description": "2-3 lines...\n\n#shorts #storytime",
   "tags": ["short story", "animation"]}

What it does:
- clones the series branch, keeps queued items that are still in the future (and their files),
  drops past ones, assigns each new video the next free posting slot that is at least
  45 minutes away, re-encodes videos to stay well under GitHub's 100 MB limit,
  writes queue.json, and force-pushes a single fresh commit (keeps the repo small).
- verifies every file URL is reachable afterwards.
"""
import argparse, datetime as dt, json, os, re, shutil, subprocess, sys, tempfile, urllib.request

REPO = "AliShanForever/shorts-media"
RAW = f"https://raw.githubusercontent.com/{REPO}"
PKT = dt.timezone(dt.timedelta(hours=5))

SERIES = {
    # series: channel key (must match the workflow's CHANNEL_CONNECTIONS), YouTube category, language, daily slots (PKT)
    "stories": dict(channel="lantern_tales", category="1", lang="en", slots=["12:30", "16:30", "20:30"]),
    "desi": dict(channel="jungle_ka_boss", category="24", lang="hi", slots=["13:30", "17:30", "21:30"]),
    "songs": dict(channel="dil_ki_dhun", category="10", lang="ur", slots=["14:30", "18:30", "22:30"]),
}
MIN_LEAD = dt.timedelta(minutes=45)


def sh(*cmd, cwd=None, check=True):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    if check and r.returncode != 0:
        sys.exit(f"command failed: {' '.join(cmd)}\n{r.stdout}\n{r.stderr}")
    return r


def slot_times(cfg, start):
    """Yield posting datetimes (UTC) from today's slots onward, each >= start + MIN_LEAD."""
    day = start.astimezone(PKT).date()
    for d in range(0, 14):
        for s in cfg["slots"]:
            h, m = map(int, s.split(":"))
            t = dt.datetime(day.year, day.month, day.day, h, m, tzinfo=PKT) + dt.timedelta(days=d)
            if t >= start + MIN_LEAD:
                yield t.astimezone(dt.timezone.utc)


def encode(src, dst):
    sh("ffmpeg", "-y", "-loglevel", "error", "-i", src, "-c:v", "libx264", "-preset", "veryfast", "-crf", "23",
       "-maxrate", "5M", "-bufsize", "10M", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k",
       "-movflags", "+faststart", dst)
    if os.path.getsize(dst) > 90e6:
        sh("ffmpeg", "-y", "-loglevel", "error", "-i", src, "-c:v", "libx264", "-preset", "veryfast", "-b:v", "3M",
           "-maxrate", "3M", "-bufsize", "6M", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k",
           "-movflags", "+faststart", dst)


def thumb(src, dst):
    sh("ffmpeg", "-y", "-loglevel", "error", "-i", src, "-vf", "scale='min(1280,iw)':-2", "-q:v", "4", dst)
    if os.path.getsize(dst) > 1.9e6:
        sh("ffmpeg", "-y", "-loglevel", "error", "-i", src, "-vf", "scale='min(960,iw)':-2", "-q:v", "8", dst)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--series", required=True, choices=SERIES)
    ap.add_argument("--items", required=True)
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    cfg = SERIES[a.series]; branch = f"media-{a.series}"
    new = json.load(open(a.items))
    now = dt.datetime.now(dt.timezone.utc)

    work = tempfile.mkdtemp(prefix="queue-")
    repo = os.path.join(work, "repo")
    sh("git", "clone", "--depth", "1", "--branch", branch, f"https://github.com/{REPO}", repo)
    old = json.load(open(os.path.join(repo, "queue.json"))).get("items", [])
    keep = [it for it in old if dt.datetime.fromisoformat(it["post_at"].replace("Z", "+00:00")) > now + dt.timedelta(minutes=5)]
    taken = {it["post_at"] for it in keep}

    out = os.path.join(work, "out"); os.makedirs(os.path.join(out, "v"))
    for it in keep:  # carry over still-pending files
        for k in ("video", "thumb"):
            if it.get(k):
                shutil.copy(os.path.join(repo, it[k]), os.path.join(out, it[k]))

    slots = (t for t in slot_times(cfg, now) if t.strftime("%Y-%m-%dT%H:%M:%SZ") not in taken)
    added = []
    for n in new:
        slug = re.sub(r"[^a-z0-9-]+", "-", n["slug"].lower()).strip("-")[:60]
        at = next(slots); stamp = at.strftime("%Y-%m-%dT%H:%M:%SZ")
        uid = f"{a.series}-{at.strftime('%Y%m%d%H%M')}-{slug}"
        vrel = f"v/{uid}.mp4"; encode(n["video"], os.path.join(out, vrel))
        item = dict(id=uid, channel=cfg["channel"], post_at=stamp, video=vrel,
                    title=n["title"][:100], description=n["description"][:4900],
                    tags=[t[:60] for t in n.get("tags", [])][:20], category_id=cfg["category"],
                    language=cfg["lang"], made_for_kids=False, privacy="public")
        if n.get("thumb"):
            trel = f"v/{uid}.jpg"; thumb(n["thumb"], os.path.join(out, trel)); item["thumb"] = trel
        added.append(item)

    items = sorted(keep + added, key=lambda x: x["post_at"])
    json.dump({"series": a.series, "updated": now.strftime("%Y-%m-%dT%H:%M:%SZ"), "items": items},
              open(os.path.join(out, "queue.json"), "w"), indent=1, ensure_ascii=False)

    report = [(it["id"], dt.datetime.fromisoformat(it["post_at"].replace("Z", "+00:00")).astimezone(PKT).strftime("%a %d %b %H:%M PKT"),
               round(os.path.getsize(os.path.join(out, it["video"])) / 1e6, 1)) for it in added]
    if a.dry_run:
        print(json.dumps({"dry_run": True, "kept": len(keep), "added": report}, indent=1)); return

    pub = os.path.join(work, "pub")
    sh("git", "init", "-q", "-b", branch, pub)
    for f in os.listdir(out):
        s = os.path.join(out, f)
        (shutil.copytree if os.path.isdir(s) else shutil.copy)(s, os.path.join(pub, f))
    sh("git", "config", "user.name", "AliShanForever", cwd=pub)
    sh("git", "config", "user.email", "AliShanForever@users.noreply.github.com", cwd=pub)
    sh("git", "add", "-A", cwd=pub)
    sh("git", "commit", "-qm", f"queue {a.series} {now:%Y-%m-%d %H:%M}", cwd=pub)
    sh("git", "remote", "add", "origin", f"https://github.com/{REPO}", cwd=pub)
    sh("git", "push", "-f", "origin", f"HEAD:{branch}", cwd=pub)

    bad = []
    for it in items:
        for k in ("video", "thumb"):
            if it.get(k):
                try:
                    urllib.request.urlopen(urllib.request.Request(f"{RAW}/{branch}/{it[k]}", method="HEAD"), timeout=30)
                except Exception as e:
                    bad.append(f"{it[k]}: {e}")
    print(json.dumps({"pushed": branch, "kept": len(keep), "added": report, "unreachable": bad}, indent=1))
    if bad: sys.exit(1)


if __name__ == "__main__":
    main()
