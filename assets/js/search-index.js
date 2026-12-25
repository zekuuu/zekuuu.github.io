---
sitemap: false
---
window.DOCS_INDEX=[
{%- for d in site.docs -%}
{%- assign p = site.data.projects | where: 'slug', d.project | first -%}
{"t":{{ d.title | jsonify }},"p":{{ p.name | jsonify }},"u":{{ d.url | jsonify }},"d":{{ d.description | jsonify }},"x":{{ d.content | markdownify | strip_html | normalize_whitespace | jsonify }}}{% unless forloop.last %},{% endunless %}
{% endfor -%}
];
