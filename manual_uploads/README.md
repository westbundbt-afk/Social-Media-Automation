# Your own photos

Use this folder when an AI image is rejected and you want to post your own photo instead.

1. Name the photo after the post it replaces:
   - `tue.jpg` replaces the next Tuesday post that hasn't gone out yet (same for `sun`, `wed`, `thu`, `sat`)
   - `2026-11-08_tue.jpg` replaces the Tuesday post of a specific batch
2. Open **Add file > Upload files** and select your JPG, PNG or WEBP.
   - **Wait until the upload is fully finished and the progress bar / “Uploading … files” message has disappeared.** A full green progress bar alone does not mean the upload has finished; GitHub can leave **Commit changes** enabled prematurely.
   - Once the file is ready, select **Commit directly to the main branch**, then click **Commit changes** just once.
   - If GitHub shows HTTP 400, return to this folder in a fresh tab and check the [Use Manual Image runs](https://github.com/westbundbt-afk/Social-Media-Automation/actions/workflows/use_manual_image.yml) before retrying. A successful run may have already consumed the file. If no commit or run exists, retry after the upload has completed, or use GitHub Desktop / a direct Git commit instead. See [GitHub's community bug report](https://github.com/orgs/community/discussions/51683).
3. The **Use Manual Image** workflow starts by itself. It crops the photo to 1080x1350
   (keep the subject near the center), writes the caption for that post's city and
   language, removes the rejected AI image, and marks the post **approved**.
   It posts at its scheduled time.

The photo is removed from this folder once it is attached. Check the workflow run's
summary page to read the caption it wrote.
