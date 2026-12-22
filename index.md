---
layout: default
title: Welcome
---
<section class="welcome" markdown="1">
{% include leaf.html motif="butterfly" class="welcome-motif" %}

<h1>Welcome aboard</h1>

This blog first appeared in 2013, and although it has stuttered and banked, the thoughts in it have never died. It was started as a way of keeping in touch with the departed, and holds some of their memories; it also holds something of their melodies, still alive and changing.

My idea for it is as a place for musings about writing: about writers, about the books that got under my skin, and about putting one word after another until something stands up. It’s for other writers, and for old friends and new.

There are roughly two kinds of posts here. Fabrications, like [this one]({% post_url 2014-02-09-chicken-soup-and-determinism %}), are fiction, including stories from a fantastical world. Offerings, like [this one]({% post_url 2018-05-13-back-to-the-drawing-board-with-the-help-of-bob-ross %}), have at least one foot in what I call 'reality', until I can think of a better name for it. Some of these posts deal with sensitive topics, I hope sensitively. I've put a note at the top of those posts.

The old banner used to say: it feels like we’ve come a long way, but this is only the beginning. Not so sure about that anymore - either every moment is a beginning, or none of them are. Or both. The world is simply complicated.
</section>

<div class="doors">
  <a class="door" href="{{ '/fabrications/' | relative_url }}">
    {% include leaf.html motif="maple-leaf" %}
    <span class="door-name">Fabrications</span>
    <span class="door-note">Stories and fiction</span>
  </a>
  <a class="door" href="{{ '/offerings/' | relative_url }}">
    {% include leaf.html motif="sycamore-seed" %}
    <span class="door-name">Offerings</span>
    <span class="door-note">Posts and musings</span>
  </a>
</div>

{% include search-box.html %}

<section class="latest">
  <h2>Latest</h2>
  {% include post-list.html posts=site.posts limit=3 show_section=true empty="Nothing posted yet. The first paper boats are still being folded." %}
</section>
