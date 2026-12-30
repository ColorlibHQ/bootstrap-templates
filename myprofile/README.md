# MyProfile

A one-page CV for a freelancer or a job seeker, built on Bootstrap 6
(6.0.0-alpha.2) without jQuery and without a build step.

Open the page through a web server, for example `python3 -m http.server`. When
you open it as a file from the disk, the browser blocks the scripts.

## Files

| File | What it holds |
| --- | --- |
| `index.html` | The whole CV. A comment stands above each section |
| `assets/css/style.css` | The design. Colours and sizes stand at the top |
| `assets/css/base.css` | Brings the orange into the Bootstrap button |
| `assets/js/main.js` | Reviews and large picture view |
| `assets/js/base.js` | The form |
| `assets/vendor/bootstrap6/` | Bootstrap |
| `img/` | Photo, portfolio and reviewers (AVIF and JPG) |

## Make it yours

- Photo: replace `img/damian-keller.jpg` and `.avif`, 745 x 894 px or the same
  shape. If you have no AVIF file, delete the `<source>` line above the image.
- Social and marketplace links point to the start pages of these services. Put
  the addresses of your own profiles there.
- Skills: write the number twice, in the text and in `--value`.
- Jobs and schools: copy or delete an `<article class="entry">`.
- Portfolio: copy a block `<a class="work">`. The small picture is 680 x 510 px,
  the large one (`-large`) 1500 x 1125 px. The text under the large picture
  stands in `data-text`.
- Reviews: copy an `<li class="review">` and set the stars in `--stars`, in the
  label and in the number. The dots and buttons count the reviews themselves. A
  person without a photo gets two letters: `<span class="initials">`.

## Colours and font

- Colours: the list at the top of `style.css`. `--brand` is the orange of the
  top line, the bars and the button. `--brand-text` is a darker orange for small
  text on the grey page.
- Font: replace the `@font-face` rules and the name "Hind" in `style.css`, and
  the two preload lines in the head of `index.html`.

## Form

The form checks its fields but sends nothing. In `initDemoForms()` in `base.js`
a comment marks the line for your own request. Or remove `data-demo-form` and
`novalidate` from the form and give it an `action` and `method="post"`; the
browser then sends it as usual.

## Print

The browser's print command gives a CV on white paper, without the form, the
buttons and the footer. "Save as PDF" in the print window makes a file.

## Browsers

Bootstrap 6 is an alpha version and needs Chrome or Edge 130, Firefox 132 or
Safari 18 and newer.

Person, employers, schools, projects, reviews and numbers are invented.
Licences: `CREDITS.txt`.
