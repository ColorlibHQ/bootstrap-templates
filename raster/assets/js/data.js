/* What the scripts need to know. The same names, sizes and prices also stand in the
   pages, so change both: README.md says where. */

/* One entry per project in portfolio.html, in the same order.
   slug  the data-slug of the project in the page, and the end of its address
   id    the discipline as the filter button spells it (data-set-discipline)
   w, h  proportions of the picture
   page  only for a project with a page of its own; the others open in the dialog */
export const PROJECTS = [
  {
    slug: "eastwater-ferry",
    name: "Eastwater Ferry",
    discipline: "Signage",
    id: "signage",
    year: 2026,
    size: "1200 × 800 mm",
    w: 1200,
    h: 800,
    place: "New York",
    client: "Eastwater Ferry Company",
    kind: "Pier sign, enamelled steel",
    text: "Four piers, two boats and a crowd that decides in ten seconds. The pier number is as tall as the sign allows, so it can be read from the water. Times are on loose plates that the crew changes by hand.",
    alt: "Yellow sign with a black figure 4 as tall as the panel, an arrow and two destinations",
    src: "img/covers/eastwater-ferry.svg"
  },
  {
    slug: "nocturne",
    name: "Nocturne",
    discipline: "Identity",
    id: "identity",
    year: 2026,
    size: "594 × 841 mm",
    w: 594,
    h: 841,
    place: "London",
    client: "Orrery Hall",
    kind: "Season poster, one of six",
    text: "Twenty late concerts between October and March, one for each phase of the moon as we drew it. The same twenty discs become the tickets, the programme and the row of lamps over the stage door.",
    alt: "Blue poster with twenty moons going from new to full and back, and the word Nocturne",
    src: "img/covers/nocturne.svg"
  },
  {
    slug: "weight",
    name: "Weight",
    discipline: "Exhibitions",
    id: "exhibitions",
    year: 2025,
    size: "1016 × 1524 mm",
    w: 1016,
    h: 1524,
    place: "London",
    client: "Brannock Gallery",
    kind: "Street poster",
    text: "An exhibition about things that press down: anvils, paperweights, a safe door. The title gains weight line by line. Inside, each room is set one step heavier than the room before.",
    alt: "White poster with the word weight seven times, from hairline thin to very heavy",
    src: "img/covers/weight.svg"
  },
  {
    slug: "halden-baths",
    name: "Halden Baths",
    discipline: "Signage",
    id: "signage",
    year: 2025,
    size: "900 × 1200 mm",
    w: 900,
    h: 1200,
    place: "London",
    client: "Halden Baths Trust",
    kind: "Depth panel, glazed tile",
    text: "A public swimming pool from 1934 gets signs made of the only material that never minded the water: its own tile.",
    alt: "Red tiled panel with the depth 1.8 in white tiles above a black arrow pointing down",
    src: "img/covers/halden-baths.svg",
    page: "portfolio-single.html"
  },
  {
    slug: "quarter",
    name: "Quarter",
    discipline: "Identity",
    id: "identity",
    year: 2024,
    size: "640 × 640 mm",
    w: 640,
    h: 640,
    place: "New York",
    client: "Quarter Chess Club",
    kind: "Playing board, silkscreen on ply",
    text: "One quarter circle, turned four ways on eight by eight squares. The pattern is the board, the wrapping paper and the floor of the club room. No two boards in the club are turned alike.",
    alt: "Black and white pattern of quarter circles on a chessboard, three of them red",
    src: "img/covers/quarter.svg"
  },
  {
    slug: "low-water",
    name: "Low Water",
    discipline: "Books",
    id: "books",
    year: 2024,
    size: "210 × 270 mm",
    w: 210,
    h: 270,
    place: "London",
    client: "Esi Marlowe",
    kind: "Book, 160 pages, cloth spine",
    text: "Forty photographs of the same mile of estuary, taken at forty low tides. The pages are arranged by the height of the water and not by date, so the book slowly runs dry.",
    alt: "Green book cover with white bands that part a red disc, titled Low Water",
    src: "img/covers/low-water.svg"
  },
  {
    slug: "loud-paper",
    name: "Loud Paper",
    discipline: "Identity",
    id: "identity",
    year: 2025,
    size: "420 × 594 mm",
    w: 420,
    h: 594,
    place: "New York",
    client: "Loud Paper print fair",
    kind: "Poster, two inks",
    text: "A fair for forty small presses. The whole identity uses two inks and gets the third for nothing where they overlap. Exhibitors receive the two plates and print their own version.",
    alt: "Poster with a red L and a blue P printed over each other, dark where they overlap",
    src: "img/covers/loud-paper.svg"
  },
  {
    slug: "night-shift",
    name: "Night Shift",
    discipline: "Exhibitions",
    id: "exhibitions",
    year: 2023,
    size: "3000 × 2000 mm",
    w: 3000,
    h: 2000,
    place: "London",
    client: "Dockside Hall",
    kind: "Billboard",
    text: "Portraits of forty-two people who work while the city sleeps, on lit panels in an unlit hall. Captions are printed at 28 point so that nobody has to use a phone as a torch. The show stayed open until two in the morning.",
    alt: "Photograph of a dark hall with lit panels and three people, across it the words Night Shift in red",
    src: "img/covers/night-shift.jpg"
  },
  {
    slug: "radio-ashdown",
    name: "Radio Ashdown",
    discipline: "Identity",
    id: "identity",
    year: 2023,
    size: "500 × 700 mm",
    w: 500,
    h: 700,
    place: "London",
    client: "Radio Ashdown",
    kind: "Studio door panel",
    text: "A village station with one transmitter on a hill. The lines run level until the signal passes through and lifts them into a letter. Each presenter has their own.",
    alt: "Black panel of thin red lines that swell to form a large letter R",
    src: "img/covers/radio-ashdown.svg"
  },
  {
    slug: "ten-chairs",
    name: "Ten Chairs",
    discipline: "Exhibitions",
    id: "exhibitions",
    year: 2022,
    size: "594 × 841 mm",
    w: 594,
    h: 841,
    place: "London",
    client: "Brannock Gallery",
    kind: "Exhibition poster",
    text: "An exhibition about sitting still. Nine chairs were behind a line on the floor and one could be used. The poster tells you which.",
    alt: "Red poster titled Ten Chairs with ten chairs in profile, nine black and one white",
    src: "img/covers/ten-chairs.svg"
  },
  {
    slug: "slab",
    name: "Slab",
    discipline: "Books",
    id: "books",
    year: 2022,
    size: "240 × 300 mm",
    w: 240,
    h: 300,
    place: "New York",
    client: "Wen Castellane",
    kind: "Book, 208 pages, open spine",
    text: "Eighteen years of tower blocks, photographed on the day the scaffolding came off. The spine is left open so that every spread lies as flat as the facades.",
    alt: "Book cover with a black and white tower block under the word Slab in red",
    src: "img/covers/slab.jpg"
  },
  {
    slug: "names-of-winds",
    name: "Names of Winds",
    discipline: "Books",
    id: "books",
    year: 2024,
    size: "148 × 210 mm",
    w: 148,
    h: 210,
    place: "New York",
    client: "Aurel Finch-Adeyemi",
    kind: "Book, 112 pages, paperback",
    text: "Forty-nine winds that somebody took the trouble to name. Every entry is set in the direction its wind blows, so the reader turns the book and not only the pages.",
    alt: "Sky blue book cover with a field of black arrows that turn around a point, one of them white",
    src: "img/covers/names-of-winds.svg"
  }
]

/* One entry per product in products.html. The key is its data-product.
   Prices in pounds, one per format. */
export const PRODUCTS = {
  two: { name: "Two", src: "img/covers/poster-two.svg", prices: { A3: 18, A2: 32, A1: 54 } },
  say: { name: "Say", src: "img/covers/poster-shorter.svg", prices: { A3: 18, A2: 32, A1: 54 } },
  and: { name: "And", src: "img/covers/poster-and.svg", prices: { A3: 18, A2: 32, A1: 54 } },
  nocturne: { name: "Nocturne", src: "img/covers/nocturne.svg", prices: { A3: 22, A2: 38, A1: 62 } },
  columns: { name: "Twelve Columns", src: "img/covers/poster-columns.svg", prices: { A3: 18, A2: 32, A1: 54 } },
  chairs: { name: "Ten Chairs", src: "img/covers/ten-chairs.svg", prices: { A3: 22, A2: 38, A1: 62 } },
  "low-water": { name: "Low Water", src: "img/covers/low-water.svg", prices: { "210 × 270 mm": 38 } },
  slab: { name: "Slab", src: "img/covers/slab.jpg", prices: { "240 × 300 mm": 45 } },
  winds: { name: "Names of Winds", src: "img/covers/names-of-winds.svg", prices: { "148 × 210 mm": 24 } },
  "halden-tile": { name: "Halden Tile", src: "img/covers/specimen-tile.svg", prices: { "210 × 297 mm": 9 } },
  eastwater: { name: "Eastwater Numerals", src: "img/covers/specimen-numerals.svg", prices: { "210 × 297 mm": 9 } }
}

/* The three poster formats */
export const SIZES = { A3: "297 × 420 mm", A2: "420 × 594 mm", A1: "594 × 841 mm" }

/* Postage in pounds, and the order value from which it is free */
export const POSTAGE = 6
export const POSTAGE_FREE = 90

/* Opening hours, Monday to Friday, in the local time of each office */
export const OFFICES = [
  { id: "london", name: "London", tz: "Europe/London", open: "09:30", close: "18:00" },
  { id: "new-york", name: "New York", tz: "America/New_York", open: "09:00", close: "17:30" }
]

/* The Halden tile alphabet. One string per row, # is a filled tile. */
export const TILES = {
  "A": [
    '.###.',
    '#...#',
    '#...#',
    '#####',
    '#...#',
    '#...#',
    '#...#'
  ],
  "B": [
    '####.',
    '#...#',
    '#...#',
    '####.',
    '#...#',
    '#...#',
    '####.'
  ],
  "C": [
    '.####',
    '#....',
    '#....',
    '#....',
    '#....',
    '#....',
    '.####'
  ],
  "D": [
    '####.',
    '#...#',
    '#...#',
    '#...#',
    '#...#',
    '#...#',
    '####.'
  ],
  "E": [
    '#####',
    '#....',
    '#....',
    '####.',
    '#....',
    '#....',
    '#####'
  ],
  "F": [
    '#####',
    '#....',
    '#....',
    '####.',
    '#....',
    '#....',
    '#....'
  ],
  "G": [
    '.####',
    '#....',
    '#....',
    '#.###',
    '#...#',
    '#...#',
    '.####'
  ],
  "H": [
    '#...#',
    '#...#',
    '#...#',
    '#####',
    '#...#',
    '#...#',
    '#...#'
  ],
  "I": [
    '###',
    '.#.',
    '.#.',
    '.#.',
    '.#.',
    '.#.',
    '###'
  ],
  "J": [
    '..###',
    '...#.',
    '...#.',
    '...#.',
    '...#.',
    '#..#.',
    '.##..'
  ],
  "K": [
    '#...#',
    '#..#.',
    '#.#..',
    '##...',
    '#.#..',
    '#..#.',
    '#...#'
  ],
  "L": [
    '#....',
    '#....',
    '#....',
    '#....',
    '#....',
    '#....',
    '#####'
  ],
  "M": [
    '#...#',
    '##.##',
    '#.#.#',
    '#.#.#',
    '#...#',
    '#...#',
    '#...#'
  ],
  "N": [
    '#...#',
    '##..#',
    '##..#',
    '#.#.#',
    '#..##',
    '#..##',
    '#...#'
  ],
  "O": [
    '.###.',
    '#...#',
    '#...#',
    '#...#',
    '#...#',
    '#...#',
    '.###.'
  ],
  "P": [
    '####.',
    '#...#',
    '#...#',
    '####.',
    '#....',
    '#....',
    '#....'
  ],
  "Q": [
    '.###.',
    '#...#',
    '#...#',
    '#...#',
    '#.#.#',
    '#..#.',
    '.##.#'
  ],
  "R": [
    '####.',
    '#...#',
    '#...#',
    '####.',
    '#.#..',
    '#..#.',
    '#...#'
  ],
  "S": [
    '.####',
    '#....',
    '#....',
    '.###.',
    '....#',
    '....#',
    '####.'
  ],
  "T": [
    '#####',
    '..#..',
    '..#..',
    '..#..',
    '..#..',
    '..#..',
    '..#..'
  ],
  "U": [
    '#...#',
    '#...#',
    '#...#',
    '#...#',
    '#...#',
    '#...#',
    '.###.'
  ],
  "V": [
    '#...#',
    '#...#',
    '#...#',
    '#...#',
    '#...#',
    '.#.#.',
    '..#..'
  ],
  "W": [
    '#...#',
    '#...#',
    '#...#',
    '#.#.#',
    '#.#.#',
    '##.##',
    '#...#'
  ],
  "X": [
    '#...#',
    '#...#',
    '.#.#.',
    '..#..',
    '.#.#.',
    '#...#',
    '#...#'
  ],
  "Y": [
    '#...#',
    '#...#',
    '.#.#.',
    '..#..',
    '..#..',
    '..#..',
    '..#..'
  ],
  "Z": [
    '#####',
    '....#',
    '...#.',
    '..#..',
    '.#...',
    '#....',
    '#####'
  ],
  "0": [
    '.###.',
    '#...#',
    '#...#',
    '#...#',
    '#...#',
    '#...#',
    '.###.'
  ],
  "1": [
    '.#.',
    '##.',
    '.#.',
    '.#.',
    '.#.',
    '.#.',
    '###'
  ],
  "2": [
    '####.',
    '....#',
    '....#',
    '.###.',
    '#....',
    '#....',
    '#####'
  ],
  "3": [
    '####.',
    '....#',
    '....#',
    '.###.',
    '....#',
    '....#',
    '####.'
  ],
  "4": [
    '#..#.',
    '#..#.',
    '#..#.',
    '#####',
    '...#.',
    '...#.',
    '...#.'
  ],
  "5": [
    '#####',
    '#....',
    '#....',
    '####.',
    '....#',
    '....#',
    '####.'
  ],
  "6": [
    '.###.',
    '#....',
    '#....',
    '####.',
    '#...#',
    '#...#',
    '.###.'
  ],
  "7": [
    '#####',
    '....#',
    '....#',
    '...#.',
    '..#..',
    '..#..',
    '..#..'
  ],
  "8": [
    '.###.',
    '#...#',
    '#...#',
    '.###.',
    '#...#',
    '#...#',
    '.###.'
  ],
  "9": [
    '.###.',
    '#...#',
    '#...#',
    '.####',
    '....#',
    '....#',
    '.###.'
  ],
  ".": [
    '.',
    '.',
    '.',
    '.',
    '.',
    '.',
    '#'
  ],
  "!": [
    '#',
    '#',
    '#',
    '#',
    '#',
    '.',
    '#'
  ],
  "?": [
    '####.',
    '....#',
    '....#',
    '.###.',
    '.#...',
    '.....',
    '.#...'
  ],
  ">": [
    '..#..',
    '...#.',
    '....#',
    '#####',
    '....#',
    '...#.',
    '..#..'
  ],
  " ": [
    '..',
    '..',
    '..',
    '..',
    '..',
    '..',
    '..'
  ]
}
