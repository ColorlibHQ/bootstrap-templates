Haven Homes - estate agent template (Bootstrap 6 alpha)
=======================================================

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
index.html      home page with search, homes for sale, valuation form and agents
property.html   page for one home

What you connect
----------------
Your own homes, and a mail or form service for the valuation and viewing forms.
The search and the filters already work with the six sample homes.

Known message in the browser console
------------------------------------
"Bootstrap doesn't allow more than one instance per element ... bs.combobox" comes from
Bootstrap 6.0.0-alpha.1 itself. Nothing visible breaks.

Photo sources: CREDITS.txt
