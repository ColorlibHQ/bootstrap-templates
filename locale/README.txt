Locale - city directory template (Bootstrap 6 alpha)
====================================================

Open it through a local web server
----------------------------------
The scripts are JavaScript modules. Browsers do not load modules from a page that was
opened by double-click, so search, menus and dark mode stay still. Start a small web
server in this folder instead, for example:

  npx serve .
  python3 -m http.server 8000

Then open the address it prints. On normal web hosting everything works without a step.

Pages
-----
index.html     home page with search, categories, map and guides
listing.html   page for one place

What you connect
----------------
Your places, the filter drawer and sorting, a real map, and the review form.
The search bar, the categories and saved places already work with the sample places.

Known message in the browser console
------------------------------------
"Bootstrap doesn't allow more than one instance per element ... bs.combobox" comes from
Bootstrap 6.0.0-alpha.1 itself. Nothing visible breaks.

Photo sources: CREDITS.txt
