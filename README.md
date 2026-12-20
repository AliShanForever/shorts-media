# shorts-media

Hosting and posting queue for daily Shorts.

- `media-stories`, `media-desi`, `media-songs` branches: `queue.json` + video/thumbnail files, rewritten by each daily video task with `queue_push.py`.
- Zapier workflow "Post queued Shorts to YouTube" runs hourly and uploads each item whose `post_at` falls in the last hour to its channel.

Posting slots (PKT): stories 12:30 / 16:30 / 20:30 · desi 13:30 / 17:30 / 21:30 · songs 14:30 / 18:30 / 22:30. Videos post at the next full hour after their slot.
