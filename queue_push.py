#!/usr/bin/env python3
"""Queue finished Shorts for Ali's Zapier workflow "Post queued Shorts" (YouTube + Instagram + Facebook).

The workflow runs every hour on the hour. At 13:00, 18:00 and 23:00 PKT it reads queue.json on the
`media-queue` branch of AliShanForever/shorts-media and posts every item whose post_at fell in the
past hour to that brand's YouTube channel (where connected), Instagram account and Facebook Page.

Usage (from the daily Shorts job, after the videos are rendered and checked):
  python3 queue_push.py --items items.json [--dry-run]

items.json = list of objects, one per video:
  {"brand": "lantern_tales" | "jungle_ka_boss" | "dil_ki_dhun",
   "slug": "lantern-that-ate-the-dark",            # letters, digits, hyphens
   "video": "/abs/path/final.mp4",
   "thumb": "/abs/path/cover.jpg",                   # 1080x1920 or 1280x720 cover; used as YouTube thumbnail
   "yt_title": "The Lantern That Eats Your Fears #Shorts",   # < 100 chars
   "yt_description": "2-3 lines ...\n\n#shorts #storytime",
   "yt_tags": ["short story", "animation"],
   "caption": "Instagram/Facebook caption with hook, hashtags and 'Made with AI voices.'",
   "fb_title": "The Lantern That Eats Your Fears"}

What it does:
- clones the media-queue branch, keeps items still in the future (and their files), drops past ones,
- gives each new video the next free slot for its brand (12:30, 17:30, 22:30 PKT; at least 45 min away),
- re-encodes videos to H.264/AAC, 30 fps, well under 100 MB, and shrinks thumbnails under 2 MB,
- writes queue.json and force-pushes ONE fresh commit (old videos drop out, so the repo stays small),
- checks every file URL answers 200 and prints each video's posting time.
"""
import argparse, datetime as dt, json, os, re, shutil, subprocess, sys, tempfile, time, urllib.request

REPO = "AliShanForever/shorts-media"
BRANCH = "media-queue"
RAW = f"https://raw.githubusercontent.com/{REPO}/{BRANCH}"
PKT = dt.timezone(dt.timedelta(hours=5))
SLOTS = ["12:30", "17:30", "22:30"]
MIN_LEAD = dt.timedelta(minutes=45)
BRANDS = {
    "lantern_tales": dict(category="1", lang="en"),
    "jungle_ka_boss": dict(category="24", lang="hi"),
    "dil_ki_dhun": dict(category="10", lang="ur"),
}


def sh(*cmd, cwd=None):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"command failed: {' '.join(cmd)}\n{r.stdout}\n{r.stderr}")
    return r


def slot_times(start):
    day = start.astimezone(PKT).date()
    for d in range(0, 14):
        for s in SLOTS:
            h, m = map(int, s.split(":"))
            t = dt.datetime(day.year, day.month, day.day, h, m, tzinfo=PKT) + dt.timedelta(days=d)
            if t >= start + MIN_LEAD:
                yield t.astimezone(dt.timezone.utc)


def encode(src, dst):
    base = ["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-c:v", "libx264", "-preset", "veryfast",
            "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "aac", "-ar", "44100", "-movflags", "+faststart"]
    sh(*base[:6], *base[6:], "-crf", "23", "-maxrate", "5M", "-bufsize", "10M", "-b:a", "160k", dst)
    if os.path.getsize(dst) > 90e6:
        sh(*base, "-b:v", "3M", "-maxrate", "3M", "-bufsize", "6M", "-b:a", "128k", dst)


def thumb(src, dst):
    sh("ffmpeg", "-y", "-loglevel", "error", "-i", src, "-vf", "scale='min(1280,iw)':-2", "-q:v", "4", dst)
    if os.path.getsize(dst) > 1.9e6:
        sh("ffmpeg", "-y", "-loglevel", "error", "-i", src, "-vf", "scale='min(960,iw)':-2", "-q:v", "8", dst)


def ok(url):
    try:
        urllib.request.urlopen(urllib.request.Request(url, method="HEAD"), timeout=30)
        return True
    except Exception:
        return False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--items", required=True)
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    new = json.load(open(a.items))
    now = dt.datetime.now(dt.timezone.utc)
    for n in new:
        if n.get("brand") not in BRANDS:
            sys.exit(f"unknown brand {n.get('brand')!r}; use one of {list(BRANDS)}")
        for k in ("slug", "video", "yt_title", "yt_description", "caption"):
            if not n.get(k):
                sys.exit(f"item for {n['brand']} is missing {k}")

    work = tempfile.mkdtemp(prefix="queue-")
    repo = os.path.join(work, "repo")
    sh("git", "clone", "--depth", "1", "--branch", BRANCH, f"https://github.com/{REPO}", repo)
    old = json.load(open(os.path.join(repo, "queue.json"))).get("items", [])
    keep = [it for it in old if dt.datetime.fromisoformat(it["post_at"].replace("Z", "+00:00")) > now + dt.timedelta(minutes=5)]

    out = os.path.join(work, "out"); os.makedirs(os.path.join(out, "v"))
    for it in keep:
        for k in ("video", "thumb"):
            if it.get(k):
                shutil.copy(os.path.join(repo, it[k]), os.path.join(out, it[k]))

    taken = {(it["brand"], it["post_at"]) for it in keep}
    added = []
    for n in new:
        cfg = BRANDS[n["brand"]]
        at = next(t for t in slot_times(now) if (n["brand"], t.strftime("%Y-%m-%dT%H:%M:%SZ")) not in taken)
        stamp = at.strftime("%Y-%m-%dT%H:%M:%SZ"); taken.add((n["brand"], stamp))
        slug = re.sub(r"[^a-z0-9-]+", "-", n["slug"].lower()).strip("-")[:50]
        uid = f"{n['brand'].replace('_', '-')}-{at.strftime('%Y%m%d%H%M')}-{slug}"
        vrel = f"v/{uid}.mp4"; encode(n["video"], os.path.join(out, vrel))
        title = n["yt_title"].strip()
        if "#shorts" not in title.lower():
            title = (title[:91] + " #Shorts")
        item = dict(id=uid, brand=n["brand"], post_at=stamp, video=vrel,
                    yt_title=title[:100], yt_description=n["yt_description"][:4900],
                    yt_tags=[t[:60] for t in n.get("yt_tags", [])][:20], yt_category=cfg["category"],
                    language=cfg["lang"], caption=n["caption"][:2150],
                    fb_title=(n.get("fb_title") or re.sub(r"\s*#shorts\s*", "", title, flags=re.I)).strip()[:250])
        if n.get("thumb"):
            trel = f"v/{uid}.jpg"; thumb(n["thumb"], os.path.join(out, trel)); item["thumb"] = trel
        added.append(item)

    items = sorted(keep + added, key=lambda x: x["post_at"])
    json.dump({"updated": now.strftime("%Y-%m-%dT%H:%M:%SZ"), "items": items},
              open(os.path.join(out, "queue.json"), "w"), indent=1, ensure_ascii=False)
    report = [dict(id=it["id"], brand=it["brand"],
                   posts_at=(dt.datetime.fromisoformat(it["post_at"].replace("Z", "+00:00")).astimezone(PKT)
                             + dt.timedelta(minutes=30)).strftime("%a %d %b %H:%M PKT"),
                   mb=round(os.path.getsize(os.path.join(out, it["video"])) / 1e6, 1)) for it in added]
    if a.dry_run:
        print(json.dumps({"dry_run": True, "kept": len(keep), "added": report}, indent=1)); return

    pub = os.path.join(work, "pub")
    sh("git", "init", "-q", "-b", BRANCH, pub)
    for f in os.listdir(out):
        s = os.path.join(out, f)
        (shutil.copytree if os.path.isdir(s) else shutil.copy)(s, os.path.join(pub, f))
    sh("git", "config", "user.name", "AliShanForever", cwd=pub)
    sh("git", "config", "user.email", "AliShanForever@users.noreply.github.com", cwd=pub)
    sh("git", "add", "-A", cwd=pub)
    sh("git", "commit", "-qm", f"queue {now:%Y-%m-%d %H:%M}", cwd=pub)
    sh("git", "remote", "add", "origin", f"https://github.com/{REPO}", cwd=pub)
    sh("git", "push", "-f", "origin", f"HEAD:{BRANCH}", cwd=pub)

    bad = []
    for it in added:
        for k in ("video", "thumb"):
            if it.get(k):
                url = f"{RAW}/{it[k]}"
                for _ in range(8):
                    if ok(url): break
                    time.sleep(15)
                else:
                    bad.append(url)
    print(json.dumps({"pushed": BRANCH, "kept": len(keep), "added": report, "unreachable": bad}, indent=1))
    if bad: sys.exit(1)


if __name__ == "__main__":
    main()
