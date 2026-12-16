# blog

Site for **Iceberg-Deep** — security field notes, tools, and Hack The Box write-ups.

🔗 **Live:** https://iceberg-deep.io/

Built with [Jekyll](https://jekyllrb.com/) and served by GitHub Pages. Dark, terminal-flavored theme; no build tooling beyond Jekyll itself.

## Contents

- **Write-ups** — HTB box walkthroughs (`bankrobber.md`, `json.md`, `forest.md`), written to teach the thought process rather than read like a client report.
- **Blog** — short "today I learned" notes in `_posts/`, listed at the [blog index](https://iceberg-deep.io/blog/).

## Structure

```
_config.yml        Jekyll config (baseurl: empty for the custom-domain root)
index.html         home page (hero, bio, write-up cards)
blog.html          blog post index
*.md               HTB write-ups (use layout: writeup)
_posts/            dated blog posts (use layout: post)
_layouts/          default / post / writeup templates
img/               avatars, logos, screenshots
```

## Adding content

- **Blog post** — copy `_editorial/TEMPLATE.md` to `_posts/YYYY-MM-DD-slug.md`. Use the [editorial standard and 12 scores](_editorial/STANDARD.md). Run `python3 _editorial/check.py > /tmp/review.csv` to inventory the archive.
  ```yaml
  ---
  layout: post
  title: "Large Heading."
  subtitle: "Smaller heading that lands the hook."
  date: YYYY-MM-DD
  description: "Per-post link-preview promise, ~160-200 chars, in voice."
  image: /assets/og/slug.png
  tags: [tag-one, tag-two]
  ---
  ```
  - **Voice cadence:** cold-open hook, a thematic ASCII art code block right after the first paragraph, short `##` section turns, visceral/confident tone, edge aimed at the work not the reader, one-line takeaway and ASCII sign-off to close. Short field notes get compact frames from the layout.
  - **Link preview is required.** A real `description:` + a 1200×630 `image:` are what make the post look like it has substance everywhere (Discord/iMessage/LinkedIn all read the same `og:` tags). Generate the card in-style:
    ```bash
    scripts/og-card.sh slug "cat slug.md" "Title 1" "Title 2" "Subtitle." "tag · tag · tag"
    ```
  - OG/Twitter tags are emitted from front matter by `_includes/meta.html` (wired into `<head>`); site-level fallbacks live in `_config.yml` (`description`, `default_image`).
- **Write-up** — add a `*.md` at the repo root with `layout: writeup`, then link it from a card in `index.html`.

## Local preview

```bash
bundle exec jekyll serve   # http://localhost:4000/
```

## Write-up recovery

The original plaintext for the July 2026 HTB posts is backed up in the **private** `iceberg-deep/blog-archive` repository under `source-writeups/`. An authorized maintainer can restore a post from that repository even if its encryption passphrase is lost. The private archive's `source-writeups/RECOVERY.md` has the release steps. Verify retirement before publishing a source file; active-machine solutions stay private.

For future posts, `scripts/writeup-seal.js seal` requires `WRITEUP_BACKUP_DIR` to point to a clean checkout of that private archive. The script verifies the GitHub repository is private, commits and pushes the plaintext source, and only then encrypts the public copy. `WRITEUP_PASS` supplies the passphrase locally; never commit it or paste it into a command argument.

Retirement does not decrypt a post by itself. A maintainer must verify the machine's status and publish the backed-up source, updating the post and `_data/writeups.yml` at the same time.
