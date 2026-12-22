---
layout: default
title: Drafts
permalink: /drafts/
noindex: true
sitemap: false
---
<h1>Drafts</h1>

<p class="lede">Posts marked <code>draft: true</code>. They aren't linked from anywhere on the site, but anyone with the address can open them.</p>

{%- assign drafts = site.posts | where: "draft", true -%}
{%- if drafts.size > 0 -%}
<ul class="post-list">
  {%- for post in drafts -%}
  <li><a class="post-title" href="{{ post.url | relative_url }}">{{ post.title }}</a>
  <span class="post-meta">{{ post.categories | first | capitalize }}</span></li>
  {%- endfor -%}
</ul>
{%- else -%}
<p class="empty">No drafts at the moment.</p>
{%- endif -%}
