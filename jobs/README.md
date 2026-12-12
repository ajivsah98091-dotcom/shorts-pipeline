# Jobs

`jobs/<id>.sh` is a bash script that runs on the GitHub runner from `/home/user`. It works like a `sandbox_exec` command in the old Higgsfield sandbox.

| Item | Convention |
|---|---|
| Job id | `<channel>-<episode>-<stage>`, e.g. `usvseu-39-snap`, `usvseu-39-render`, `10kf-lunch_1119-render` |
| Starting a run | Push a new or changed `jobs/<id>.sh`. To repeat the same script, change it (e.g. a `# try 2` line) or use *Run workflow* with the id |
| Output files | Runner writes `jobs/<id>.log` (tail), `jobs/<id>.status` (`rc=0` means success) and `jobs/<id>.urls` (public release URLs) |
| Publishing | List files to publish in `$PUBLISH`, one path per line, relative to `/home/user` or absolute |
| Images | Snapshot PNGs in `snap/` are not committed. Make a montage JPG next to the episode files (e.g. `kit/usvseu_39/snap.jpg`) so the session can look at it |
