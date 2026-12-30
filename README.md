# shorts-media

Hosting and posting queue for daily Shorts.

- `media-stories`, `media-desi`, `media-songs` branches: `queue.json` + video/thumbnail files, rewritten by each daily video task with `queue_push.py`.
- Zapier workflow "Post queued Shorts to YouTube" runs hourly and uploads each item whose `post_at` falls in the last hour to its channel.

Posting slots (PKT): stories 12:30 / 16:30 / 20:30 · desi 13:30 / 17:30 / 21:30 · songs 14:30 / 18:30 / 22:30. Videos post at the next full hour after their slot.

## Paper Age History films

New films go in `youtube-pending.json` under `paper-age-history` (with `vertical_url` and `cover` when they exist), never under `lantern-tales`. The daily YouTube job uploads them; the daily Shorts job posts `paper-age-queue.json` to Instagram and Facebook, one film per day.

Instagram, Paper Age History (Ali, 2026-12-27): films go up in parts under 3 minutes, never as one long reel, because Instagram does not suggest longer reels to non-followers. `tools/paper/split_parts.py` cuts them and writes the queue's `instagram_parts`. Facebook and YouTube still get the whole film.
