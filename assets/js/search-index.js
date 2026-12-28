---
sitemap: false
---
{%- assign help = site.help | sort: 'order' -%}
{%- assign all = site.docs | concat: help -%}
window.DOCS_INDEX=[
{%- for d in all -%}
{%- assign p = site.data.projects | where: 'slug', d.project | first -%}
{%- assign root = '/docs/' | append: d.project | append: '/' -%}
{%- assign parts = d.content | markdownify | split: '<h2 id="' -%}
{"t":{{ d.title | jsonify }},"p":{% if d.collection == 'help' %}"Help"{% else %}{{ p.name | jsonify }}{% endif %},"u":{{ d.url | jsonify }},"d":{{ d.description | jsonify }},"r":{% if d.url == root %}1{% else %}0{% endif %},"s":[
{%- for part in parts -%}
{%- if forloop.first -%}{"i":"","h":"","x":{{ part | strip_html | normalize_whitespace | jsonify }}}
{%- else -%}
{%- assign id = part | split: '"' | first -%}
{%- assign head = part | split: '</h2>' | first -%}
{%- assign mark = id | append: '">' -%}
,{"i":{{ id | jsonify }},"h":{{ head | remove_first: mark | strip_html | normalize_whitespace | jsonify }},"x":{{ part | remove_first: head | strip_html | normalize_whitespace | jsonify }}}
{%- endif -%}
{%- endfor -%}
]}{% unless forloop.last %},{% endunless %}
{% endfor -%}
];
