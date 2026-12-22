# How to add a post

Every post is one text file in the `_posts` folder. The old posts from 2011 to 2023 live in `_posts/archive`, which Pages CMS shows as **Old posts**, so the main Posts list stays short and quick to open.

1. On GitHub, open the `_posts` folder and choose **Add file → Create new file**.
2. Name it with the date and a short title, joined by hyphens, ending in `.md`:
   `2027-01-05-the-paper-boat.md`
3. Start the file with this header, then write the post below it:

```
---
title: "The Paper Boat"
categories: [fabrications]
---

Your story starts here. Leave a blank line between paragraphs.
```

Use `categories: [fabrications]` for stories and fiction, or
`categories: [offerings]` for posts and musings.

4. Press **Commit changes**. The site updates by itself within a minute or two.

## Small extras

- *Italics* with single stars, **bold** with double stars.
- A quote: start the line with `> `.
- A picture: upload it into `assets/img/posts/`, then write
  `![What the picture shows]({{ '/assets/img/posts/my-picture.jpg' | relative_url }})`.
- The first paragraph is shown as the post's teaser in lists.

## Things to replace

Boxes with a dashed orange border on the site are placeholders. Their text is in
`index.md` (welcome), `about.md`, `fabrications/index.md` and `offerings/index.md`.
Your name for the footer is `author:` in `_config.yml`.

## If you rename the repository

Change `baseurl:` in `_config.yml` to the new name (for example `"/new-name"`).

## Drafts: see a post on the site before it goes live

Add `draft: true` to the header:

```
---
title: "The Paper Boat"
categories: [fabrications]
draft: true
---
```

Commit it as usual. The post gets its own page, with a dashed "Draft" note at the
top, but it isn't listed on the site, in the feed or for search engines. Find it at
https://unquietfabrications.com/drafts/. When it's ready, delete the
`draft: true` line and commit again.

Remember the repository is public: anyone who goes looking can read a draft.
Keep anything private off GitHub altogether.

## Scheduled posts

Give the file a future date, for example `2027-01-01-new-year.md`, without
`draft: true`. It stays hidden until that day. Every morning at 06:00 (UK time in
winter) the site rebuilds by itself and the post appears. The job is called
"Daily rebuild" in the repository's Actions tab, where you can also run it by hand.

GitHub pauses daily jobs in a repository that has had no changes for 60 days.
If that happens, the Actions tab shows a button to switch it back on.

## Links and videos

- A link: `[the words to click](https://example.com)`
- A YouTube video: copy the code after `v=` in its address (for
  `https://www.youtube.com/watch?v=abc123XYZ` it's `abc123XYZ`), then put this on
  its own line: `{% include youtube.html id="abc123XYZ" title="What the video is" %}`

## A picture for lists and link previews

Add a `thumbnail:` line to the header, pointing at a picture in `assets/img/posts/`:

```
thumbnail: /assets/img/posts/my-picture.jpg
```

It shows as a small square beside the post in Latest and in the section lists,
and as the preview when someone shares the post's link. Square-ish pictures work
best. Without one, the list shows a leaf, seed or butterfly instead. In Pages CMS
it's the "Picture for lists and link previews" field.

## A picture at the top of a post

Use the "Picture at the top of the post" field (front matter `image:`), not a picture
inside the text. It shows above the post, and the editor can't change it by accident.

## Tags and series

**Tags** connect posts to each other. Add them in the post's front matter (or in the Tags box in Pages CMS):

    tags: [the old blog, writing life]

Each tag shows under the post's date. At the end of the post, "More in this thread" lists the other posts that share a tag. The Tags page (/tags/) lists every tag. Drafts are never listed.

**A series** is a story told in parts, for example The Mountain in sections:

    series: The Mountain
    part: 1

Each part lists all the parts in order at the end, marking "you are here".

A post that is a scene taken from a series can list the series too, with `excerpt_of: The Mountain` (it stays out of the parts list).
