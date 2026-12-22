---
layout: default
title: Index of posts
permalink: /index-of-posts/
---
<section class="post-index">
<h1>Index of posts</h1>
<p class="lede">Every post, newest first. You can also browse <a href="{{ '/tags/' | relative_url }}">by tag</a>.</p>
{%- assign live = site.posts | where_exp: "p", "p.draft != true" -%}
{%- assign years = live | group_by_exp: "p", "p.date | date: '%Y'" -%}
<p class="year-links">{% for y in years %}<a href="#y{{ y.name }}">{{ y.name }}</a>{% endfor %}</p>
{%- for y in years %}
<h2 id="y{{ y.name }}">{{ y.name }}</h2>
<ul>
{%- for p in y.items %}
  <li><a href="{{ p.url | relative_url }}">{{ p.title }}</a> <span class="post-meta">{{ p.date | date: "%-d %B" }} · {{ p.categories | first | capitalize }}</span> {% include tag-chips.html tags=p.tags %}</li>
{%- endfor %}
</ul>
{%- endfor %}
</section>
