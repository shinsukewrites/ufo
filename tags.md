---
layout: default
title: Tags
permalink: /tags/
---
<section class="tag-index">
<h1>Tags</h1>
{%- assign live = site.posts | where_exp: "p", "p.draft != true" -%}
{%- assign names = "" | split: "" -%}
{%- for p in live %}{% for t in p.tags %}{% assign names = names | push: t %}{% endfor %}{% endfor -%}
{%- assign names = names | uniq | sort_natural -%}
{%- if names.size == 0 %}<p>No tags yet.</p>{% endif -%}
<p class="post-tags">{% for t in names %}<a href="#{{ t | slugify }}">{{ t }}</a>{% endfor %}</p>
{%- for t in names %}
<h2 id="{{ t | slugify }}">{{ t }}</h2>
<ul>
{%- for p in live %}{% if p.tags contains t %}
  <li><a href="{{ p.url | relative_url }}">{{ p.title }}</a> <span class="post-meta">{{ p.date | date: "%-d %B %Y" }}</span></li>
{%- endif %}{% endfor %}
</ul>
{%- endfor %}
</section>
