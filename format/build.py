#!/usr/bin/env python3
"""Writes the pages of Format. Shared parts (head, menu, page title, footer), projects,
products, people and offices stand here once. Run: python3 build.py.
The HTML files stand on their own."""
import pathlib, textwrap
HERE = pathlib.Path(__file__).parent

ICONS = {
    'tools': '<path d="M208,34H160a14,14,0,0,0-14,14V208a14,14,0,0,0,14,14h48a14,14,0,0,0,14-14V48A14,14,0,0,0,208,34Zm2,174a2,2,0,0,1-2,2H160a2,2,0,0,1-2-2V174h26a6,6,0,0,0,0-12H158V134h26a6,6,0,0,0,0-12H158V94h26a6,6,0,0,0,0-12H158V48a2,2,0,0,1,2-2h48a2,2,0,0,1,2,2ZM76.24,27.76a6,6,0,0,0-8.48,0l-32,32A6,6,0,0,0,34,64V208a14,14,0,0,0,14,14H96a14,14,0,0,0,14-14V64a6,6,0,0,0-1.76-4.24ZM46,178V78H66V178ZM78,78H98V178H78ZM72,40.49,97.51,66h-51ZM96,210H48a2,2,0,0,1-2-2V190H98v18A2,2,0,0,1,96,210Z"/>',
    'desktop': '<path d="M208,42H48A22,22,0,0,0,26,64V176a22,22,0,0,0,22,22h74v20H96a6,6,0,0,0,0,12h64a6,6,0,0,0,0-12H134V198h74a22,22,0,0,0,22-22V64A22,22,0,0,0,208,42ZM48,54H208a10,10,0,0,1,10,10v82H38V64A10,10,0,0,1,48,54ZM208,186H48a10,10,0,0,1-10-10V158H218v18A10,10,0,0,1,208,186Z"/>',
    'bulb': '<path d="M174,232a6,6,0,0,1-6,6H88a6,6,0,0,1,0-12h80A6,6,0,0,1,174,232Zm40-128a85.56,85.56,0,0,1-32.88,67.64A18.23,18.23,0,0,0,174,186v6a14,14,0,0,1-14,14H96a14,14,0,0,1-14-14v-6a18,18,0,0,0-7-14.23h0a85.59,85.59,0,0,1-33-67.24C41.74,57.91,79.39,19.12,125.93,18A86,86,0,0,1,214,104Zm-12,0a74,74,0,0,0-75.79-74C86.17,31,53.78,64.34,54,104.42a73.67,73.67,0,0,0,28.4,57.87A29.92,29.92,0,0,1,94,186v6a2,2,0,0,0,2,2h64a2,2,0,0,0,2-2v-6a30.18,30.18,0,0,1,11.7-23.78A73.59,73.59,0,0,0,202,104Zm-20.08-9A55.58,55.58,0,0,0,137,50.08a6,6,0,1,0-2,11.84C152.38,64.84,167.13,79.6,170.08,97a6,6,0,0,0,5.91,5,6.87,6.87,0,0,0,1-.08A6,6,0,0,0,181.92,95Z"/>',
    'heart': '<path d="M240,102c0,70-103.79,126.66-108.21,129a8,8,0,0,1-7.58,0C119.79,228.66,16,172,16,102A62.07,62.07,0,0,1,78,40c20.65,0,38.73,8.88,50,23.89C139.27,48.88,157.35,40,178,40A62.07,62.07,0,0,1,240,102Z"/>',
    'rocket': '<path d="M152,224a8,8,0,0,1-8,8H112a8,8,0,0,1,0-16h32A8,8,0,0,1,152,224Zm71.62-68.17-12.36,55.63a16,16,0,0,1-25.51,9.11L158.51,200h-61L70.25,220.57a16,16,0,0,1-25.51-9.11L32.38,155.83a16.09,16.09,0,0,1,3.32-13.71l28.56-34.26a123.07,123.07,0,0,1,8.57-36.67c12.9-32.34,36-52.63,45.37-59.85a16,16,0,0,1,19.6,0c9.34,7.22,32.47,27.51,45.37,59.85a123.07,123.07,0,0,1,8.57,36.67l28.56,34.26A16.09,16.09,0,0,1,223.62,155.83Zm-139.23,34Q68.28,160.5,64.83,132.16L48,152.36,60.36,208l.18-.13ZM140,100a12,12,0,1,0-12,12A12,12,0,0,0,140,100Zm68,52.36-16.83-20.2q-3.42,28.28-19.56,57.69l23.85,18,.18.13Z"/>',
    'image': '<path d="M216,40H40A16,16,0,0,0,24,56V200a16,16,0,0,0,16,16H216a16,16,0,0,0,16-16V56A16,16,0,0,0,216,40ZM156,88a12,12,0,1,1-12,12A12,12,0,0,1,156,88Zm60,112H40V160.69l46.34-46.35a8,8,0,0,1,11.32,0h0L165,181.66a8,8,0,0,0,11.32-11.32l-17.66-17.65L173,138.34a8,8,0,0,1,11.31,0L216,170.07V200Z"/>',
    'briefcase': '<path d="M152,112a8,8,0,0,1-8,8H112a8,8,0,0,1,0-16h32A8,8,0,0,1,152,112Zm80-40V200a16,16,0,0,1-16,16H40a16,16,0,0,1-16-16V72A16,16,0,0,1,40,56H80V48a24,24,0,0,1,24-24h48a24,24,0,0,1,24,24v8h40A16,16,0,0,1,232,72ZM96,56h64V48a8,8,0,0,0-8-8H104a8,8,0,0,0-8,8Zm120,57.61V72H40v41.61A184,184,0,0,0,128,136,184,184,0,0,0,216,113.61Z"/>',
    'chat': '<path d="M169.57,72.59A80,80,0,0,0,16,104v64a16,16,0,0,0,16,16H86.67A80.15,80.15,0,0,0,160,232h64a16,16,0,0,0,16-16V152A80,80,0,0,0,169.57,72.59ZM224,216H160a64.14,64.14,0,0,1-55.68-32.43A79.93,79.93,0,0,0,174.7,89.71,64,64,0,0,1,224,152Z"/>',
    'palette': '<path d="M200.77,53.89A103.27,103.27,0,0,0,128,24h-1.07A104,104,0,0,0,24,128c0,43,26.58,79.06,69.36,94.17A32,32,0,0,0,136,192a16,16,0,0,1,16-16h46.21a31.81,31.81,0,0,0,31.2-24.88,104.43,104.43,0,0,0,2.59-24A103.28,103.28,0,0,0,200.77,53.89ZM84,168a12,12,0,1,1,12-12A12,12,0,0,1,84,168Zm0-56a12,12,0,1,1,12-12A12,12,0,0,1,84,112Zm44-24a12,12,0,1,1,12-12A12,12,0,0,1,128,88Zm44,24a12,12,0,1,1,12-12A12,12,0,0,1,172,112Z"/>',
    'dot': '<path d="M128,24A104,104,0,1,0,232,128,104.11,104.11,0,0,0,128,24Zm0,184a80,80,0,1,1,80-80A80.09,80.09,0,0,1,128,208Zm0-128a48,48,0,1,0,48,48A48.05,48.05,0,0,0,128,80Z"/>',
    'play': '<path d="M128,24A104,104,0,1,0,232,128,104.11,104.11,0,0,0,128,24Zm0,192a88,88,0,1,1,88-88A88.1,88.1,0,0,1,128,216Zm48.24-94.78-64-40A8,8,0,0,0,100,88v80a8,8,0,0,0,12.24,6.78l64-40a8,8,0,0,0,0-13.56ZM116,153.57V102.43L156.91,128Z"/>',
    'down': '<path d="M216.49,104.49l-80,80a12,12,0,0,1-17,0l-80-80a12,12,0,0,1,17-17L128,159l71.51-71.52a12,12,0,0,1,17,17Z"/>',
    'right': '<path d="M184.49,136.49l-80,80a12,12,0,0,1-17-17L159,128,87.51,56.49a12,12,0,1,1,17-17l80,80A12,12,0,0,1,184.49,136.49Z"/>',
    'left': '<path d="M168.49,199.51a12,12,0,0,1-17,17l-80-80a12,12,0,0,1,0-17l80-80a12,12,0,0,1,17,17L97,128Z"/>',
    'close': '<path d="M208.49,191.51a12,12,0,0,1-17,17L128,145,64.49,208.49a12,12,0,0,1-17-17L111,128,47.51,64.49a12,12,0,0,1,17-17L128,111l63.51-63.52a12,12,0,0,1,17,17L145,128Z"/>',
    'star': '<path d="M234.29,114.85l-45,38.83L203,211.75a16.4,16.4,0,0,1-24.5,17.82L128,198.49,77.47,229.57A16.4,16.4,0,0,1,53,211.75l13.76-58.07-45-38.83A16.46,16.46,0,0,1,31.08,86l59-4.76,22.76-55.08a16.36,16.36,0,0,1,30.27,0l22.75,55.08,59,4.76a16.46,16.46,0,0,1,9.37,28.86Z"/>',
    'half': '<path d="M239.18,97.26A16.38,16.38,0,0,0,224.92,86l-59-4.76L143.14,26.15a16.36,16.36,0,0,0-30.27,0L90.11,81.23,31.08,86a16.46,16.46,0,0,0-9.37,28.86l45,38.83L53,211.75a16.4,16.4,0,0,0,24.5,17.82L128,198.49l50.53,31.08A16.4,16.4,0,0,0,203,211.75l-13.76-58.07,45-38.83A16.43,16.43,0,0,0,239.18,97.26Zm-15.34,5.47-48.7,42a8,8,0,0,0-2.56,7.91l14.88,62.8a.37.37,0,0,1-.17.48c-.18.14-.23.11-.38,0l-54.72-33.65A8,8,0,0,0,128,181.1V32c.24,0,.27.08.35.26L153,91.86a8,8,0,0,0,6.75,4.92l63.91,5.16c.16,0,.25,0,.34.29S224,102.63,223.84,102.73Z"/>',
    'up-thumb': '<path d="M234,80.12A24,24,0,0,0,216,72H160V56a40,40,0,0,0-40-40,8,8,0,0,0-7.16,4.42L75.06,96H32a16,16,0,0,0-16,16v88a16,16,0,0,0,16,16H204a24,24,0,0,0,23.82-21l12-96A24,24,0,0,0,234,80.12ZM32,112H72v88H32Z"/>',
    'down-thumb': '<path d="M239.82,157l-12-96A24,24,0,0,0,204,40H32A16,16,0,0,0,16,56v88a16,16,0,0,0,16,16H75.06l37.78,75.58A8,8,0,0,0,120,240a40,40,0,0,0,40-40V184h56a24,24,0,0,0,23.82-27ZM72,144H32V56H72Z"/>',
    'x': '<path d="M218.12,209.56l-61-95.8,59.72-65.69a12,12,0,0,0-17.76-16.14L143.81,92.77,106.12,33.56A12,12,0,0,0,96,28H48A12,12,0,0,0,37.88,46.44l61,95.8L39.12,207.93a12,12,0,1,0,17.76,16.14l55.31-60.84,37.69,59.21A12,12,0,0,0,160,228h48a12,12,0,0,0,10.12-18.44ZM166.59,204,69.86,52H89.41l96.73,152Z"/>',
    'facebook': '<path d="M232,128a104.16,104.16,0,0,1-91.55,103.26,4,4,0,0,1-4.45-4V152h24a8,8,0,0,0,8-8.53,8.17,8.17,0,0,0-8.25-7.47H136V112a16,16,0,0,1,16-16h16a8,8,0,0,0,8-8.53A8.17,8.17,0,0,0,167.73,80H152a32,32,0,0,0-32,32v24H96a8,8,0,0,0-8,8.53A8.17,8.17,0,0,0,96.27,152H120v75.28a4,4,0,0,1-4.44,4A104.15,104.15,0,0,1,24.07,124.09c2-54,45.74-97.9,99.78-100A104.12,104.12,0,0,1,232,128Z"/>',
    'instagram': '<path d="M128,80a48,48,0,1,0,48,48A48.05,48.05,0,0,0,128,80Zm0,80a32,32,0,1,1,32-32A32,32,0,0,1,128,160ZM176,24H80A56.06,56.06,0,0,0,24,80v96a56.06,56.06,0,0,0,56,56h96a56.06,56.06,0,0,0,56-56V80A56.06,56.06,0,0,0,176,24Zm40,152a40,40,0,0,1-40,40H80a40,40,0,0,1-40-40V80A40,40,0,0,1,80,40h96a40,40,0,0,1,40,40ZM192,76a12,12,0,1,1-12-12A12,12,0,0,1,192,76Z"/>',
    'pin': '<path d="M128,16a88.1,88.1,0,0,0-88,88c0,75.3,80,132.17,83.41,134.55a8,8,0,0,0,9.18,0C136,236.17,216,179.3,216,104A88.1,88.1,0,0,0,128,16Zm0,56a32,32,0,1,1-32,32A32,32,0,0,1,128,72Z"/>',
    'mail': '<path d="M224,48H32a8,8,0,0,0-8,8V192a16,16,0,0,0,16,16H216a16,16,0,0,0,16-16V56A8,8,0,0,0,224,48Zm-8,144H40V74.19l82.59,75.71a8,8,0,0,0,10.82,0L216,74.19V192Z"/>',
    'phone': '<path d="M231.88,175.08A56.26,56.26,0,0,1,176,224C96.6,224,32,159.4,32,80A56.26,56.26,0,0,1,80.92,24.12a16,16,0,0,1,16.62,9.52l21.12,47.15,0,.12A16,16,0,0,1,117.39,96c-.18.27-.37.52-.57.77L96,121.45c7.49,15.22,23.41,31,38.83,38.51l24.34-20.71a8.12,8.12,0,0,1,.75-.56,16,16,0,0,1,15.17-1.4l.13.06,47.11,21.11A16,16,0,0,1,231.88,175.08Z"/>',
    'plus': '<path d="M150,112a6,6,0,0,1-6,6H118v26a6,6,0,0,1-12,0V118H80a6,6,0,0,1,0-12h26V80a6,6,0,0,1,12,0v26h26A6,6,0,0,1,150,112Zm78.24,116.24a6,6,0,0,1-8.48,0l-51.38-51.38a86.15,86.15,0,1,1,8.48-8.48l51.38,51.38A6,6,0,0,1,228.24,228.24ZM112,186a74,74,0,1,0-74-74A74.09,74.09,0,0,0,112,186Z"/>',
}

def icon(name, cls=''):
    return f'<svg class="icon{" " + cls if cls else ""}" viewBox="0 0 256 256" fill="currentColor" aria-hidden="true">{ICONS[name]}</svg>'

def ind(text, n):
    return textwrap.indent(textwrap.dedent(text).strip('\n'), ' ' * n)

FAVICON = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3ClinearGradient id='g'%3E%3Cstop stop-color='%23f54ea2'/%3E%3Cstop offset='1' stop-color='%23ff7676'/%3E%3C/linearGradient%3E%3Crect width='32' height='32' rx='7' fill='url(%23g)'/%3E%3Cpath d='M9 7h13v4.5H14v3.5h7v4.5h-7V25H9z' fill='%23fff'/%3E%3Ccircle cx='21.5' cy='23' r='2.3' fill='%23fff'/%3E%3C/svg%3E"

# ---------------------------------------------------------------- facts

NAV = [('index.html', 'Home'), ('portfolio.html', 'Portfolio'), ('products.html', 'Product'), ('about.html', 'About'), ('contact.html', 'Contact')]

# slug, title, client, role, title line, description, website, three pictures with alt text
PROJECTS = [
    dict(id='beautiful-office', name='Beautiful Office', kind='Website, Photography', client='Whitewall Rooms',
         role=['Photography', 'Website', 'Booking page'],
         lead='A website for meeting rooms that are booked by the hour, shown the way they look on a grey Tuesday.',
         text=['Whitewall lets meeting rooms by the hour. The old site had drawings, so people came to look first and booked later.',
               'We photographed every room in daylight, with no lamps and nothing tidied away except cables. The booking page now shows the picture, the price and the free hours together. Most visitors no longer ask for a tour.'],
         pics=[('office', 1400, 'White meeting room with a long table, eight chairs and a small cactus'),
               ('office-2', 940, 'Two rocking chairs, one black and one yellow, behind the end of a white table'),
               ('office-3', 1000, 'Grey sofa and a floor lamp beside tall windows, a white table in front')]),
    dict(id='blue-water', name='Drawing in the Blue Water', kind='Branding, Photography', client='Halden Pools',
         role=['Branding', 'Photography', 'Posters'],
         lead='A public swimming pool wanted fewer rules on its walls and more people in its water.',
         text=['Halden runs four public pools. We drew a new sign system, took down half of the notices and gave the empty walls to pictures.',
               'The swimmers are regulars, not models. We spent a week with them, mostly under water, and learned to be ready by six in the morning, when the light comes in from the side.'],
         pics=[('pool', 1400, 'Swimmer with long red hair gliding through sunlit green water'),
               ('pool-2', 1400, 'Diver in a cloud of bubbles above the tiled floor of a deep blue pool'),
               ('pool-3', 1400, 'Swimmer in light blue water, seen from above')]),
    dict(id='prominent-building', name='Prominent Building', kind='Website, Photography', client='Wedge Property Partners',
         role=['Design', 'Photography', 'Mobile design'],
         lead='A corner building from another century, let floor by floor on a website that starts with the view.',
         text=['The owners wanted to let six floors of a landmark without a single floor plan on the first page. We photographed the building from the pavement at three times of day.',
               'On the website you choose a time and a floor, and see the light you would get. The plans are one tap further. All six floors were let in four months.'],
         pics=[('building', 1400, 'Top floors of a narrow corner building under a pale morning sky'),
               ('building-2', 1400, 'The same corner building from the side, warm stone against a green-blue sky'),
               ('building-3', 1400, 'The rounded corner of the building in evening light')]),
    dict(id='pink-lips', name='Pink Lips', kind='Photography, Packaging', client='Rosa and Field Cosmetics',
         role=['Photography', 'Packaging', 'Online shop'],
         lead='Five colours, one flower and no retouching: pictures for a small make-up maker.',
         text=['Rosa and Field makes lipstick in batches of five hundred. Their pictures looked like everybody else’s, so we left out the studio look and kept the skin as it is.',
               'The flower is a camellia from the yard behind the workshop. The same pink now runs through the boxes, the labels and the online shop.'],
         pics=[('lips', 1400, 'Close view of pink lips holding a pink flower'),
               ('lips-2', 1400, 'Four open lipsticks in a row, from dark red to bright orange'),
               ('lips-3', 1400, 'Pink liquid with small and large bubbles')]),
    dict(id='orange-window', name='House With Orange Window', kind='Photography, Print', client='Linden Paint Works',
         role=['Photography', 'Colour chart', 'Print'],
         lead='A colour chart made of real houses, because nobody lives on a small paper square.',
         text=['Linden has mixed paint for wooden houses since 1954. For the new colour chart we drove to forty of them and photographed the parts people had chosen a colour for: a door, a shutter, a window.',
               'Each picture stands beside the number on the tin. Shops ask for the chart as a poster, so we printed that too.'],
         pics=[('barn', 1400, 'Dark wooden gable with a door that is orange above and blue below'),
               ('barn-2', 1400, 'Small red window with open red shutters in a black log wall'),
               ('barn-3', 1400, 'Closed yellow shutters on a red wooden wall')]),
    dict(id='explorer', name='Explorer in the East', kind='Website, Film', client='Eastfell Outdoor',
         role=['Website', 'Film', 'Photography'],
         lead='Clothes for bad weather, photographed in bad weather, by people who had to carry the cameras.',
         text=['Eastfell makes shirts and jackets that last. We walked with one of their testers for five days and photographed only what was worn on the way.',
               'The website has few words and large pictures. Every product page says how many days the piece had been worn when we took its photo.'],
         pics=[('explorer', 1400, 'Person in a red checked shirt looking over a mountain valley'),
               ('explorer-2', 1400, 'Wooded hilltop rising out of a sea of clouds'),
               ('explorer-3', 1400, 'Person in a red jacket on a rock above the clouds')]),
]
P = {p['id']: p for p in PROJECTS}

# id, name, picture, alt, text, price, stars, likes, dislikes, short line for the footer
PRODUCTS = [
    dict(id='bright-rooms', name='Bright Rooms', pic='office', alt=PROJECTS[0]['pics'][0][2], price=60, stars=4.5, up=216, down=3,
         text='Thirty photographs of white rooms in daylight: tables, chairs, windows and corners, with empty space for your own words.', short='Thirty white rooms in daylight'),
    dict(id='blue-water-set', name='Blue Water', pic='pool', alt=PROJECTS[1]['pics'][0][2], price=75, stars=5, up=423, down=2,
         text='Twenty-four photographs from a week in the pool, above and below the surface. All swimmers have agreed to the sale.', short='A week above and under water'),
    dict(id='corner-buildings', name='Corner Buildings', pic='building', alt=PROJECTS[2]['pics'][0][2], price=60, stars=4.5, up=195, down=7,
         text='Forty buildings that make the most of a narrow plot, photographed from the pavement in soft light and with plenty of sky.', short='Forty narrow plots, much sky'),
    dict(id='shades-of-pink', name='Shades of Pink', pic='lips', alt=PROJECTS[3]['pics'][0][2], price=45, stars=4.5, up=188, down=5,
         text='Eighteen close views of skin, petals, soap and lipstick. Made for cosmetics, and just as good behind a headline.', short='Skin, petals, soap and lipstick'),
    dict(id='painted-houses', name='Painted Houses', pic='barn', alt=PROJECTS[4]['pics'][0][2], price=60, stars=5, up=307, down=4,
         text='Forty doors, shutters and windows in strong colours, from the tour for the Linden colour chart. Wood grain included.', short='Forty doors, shutters, windows'),
    dict(id='above-the-clouds', name='Above the Clouds', pic='explorer', alt=PROJECTS[5]['pics'][0][2], price=75, stars=4.5, up=254, down=6,
         text='Thirty-five photographs from five days in the mountains: people, paths, rain and the hour when the fog lies below you.', short='Five days in the mountains'),
]
PR = {p['id']: p for p in PRODUCTS}

OFFICES = [
    dict(name='New York', address='210 Harbor Row, Third Floor, Brooklyn, NY 11231', mail='newyork@example.com', phone='+1 718 555 0147', tel='+17185550147'),
    dict(name='London', address='Unit 4, Framer’s Yard, 32 Copeland Lane, London SE15', mail='london@example.com', phone='+44 20 7946 0147', tel='+442079460147'),
    dict(name='Australia', address='Level 1, 18 Foundry Lane, Marrickville, Sydney NSW 2204', mail='sydney@example.com', phone='+61 2 5550 0147', tel='+61255500147'),
]

TEAM = [('team-1', 'Jeremy Slater', 'Creative Director, London', 'Portrait of Jeremy Slater in a black hat and blue sunglasses at an orange wall'),
        ('team-2', 'Arun Mehta', 'Photographer, London', 'Portrait of Arun Mehta with glasses, beard and a denim jacket outdoors'),
        ('team-3', 'Camila Duarte', 'Web Designer, New York', 'Portrait of Camila Duarte in a red knitted hat in front of red metal'),
        ('team-4', 'Chris White', 'Strategist, New York', 'Portrait of Chris White in round sunglasses and a brown shirt')]

# ---------------------------------------------------------------- parts

def picture(n, w, h, alt, sizes, small=800, lazy=True, cls=''):
    load = ' loading="lazy"' if lazy else ' fetchpriority="high"'
    return f'''<picture>
  <source srcset="img/{n}-{small}.avif {small}w, img/{n}.avif {w}w" sizes="{sizes}" type="image/avif">
  <img{f' class="{cls}"' if cls else ''} src="img/{n}-{small}.jpg" srcset="img/{n}-{small}.jpg {small}w, img/{n}.jpg {w}w" sizes="{sizes}" width="{w}" height="{h}" alt="{alt}"{load}>
</picture>'''

def stars(n):
    full, half = int(n), n % 1 > 0
    return f'<p class="stars" role="img" aria-label="Rated {n} out of 5">{icon("star") * full}{icon("half") if half else ""}</p>'

def more(href, about, label='Learn More'):
    return f'<a class="more" href="{href}">{label}<span class="visually-hidden"> about {about}</span>{icon("right")}</a>'

SOCIAL = [('x', 'X', 'https://x.com/'), ('facebook', 'Facebook', 'https://www.facebook.com/'), ('instagram', 'Instagram', 'https://www.instagram.com/')]

def social():
    rows = '\n'.join(f'  <li><a href="{u}" aria-label="Format on {n}">{icon(i)}</a></li>' for i, n, u in SOCIAL)
    return f'<ul class="social">\n{rows}\n</ul>'

def header(page):
    here = {'portfolio-single.html': 'portfolio.html'}.get(page, page)
    items = []
    for href, label in NAV:
        cur = '' if href != here else ' aria-current="page"' if href == page else ' aria-current="true"'
        items.append(f'<li class="nav-item"><a class="nav-link{" active" if href == here else ""}" href="{href}"{cur}>{label}</a></li>')
    return f'''<!-- ============ Navigation. Below 768 px it opens as a drawer ============ -->
<header class="site-header">
  <nav class="site-nav edge md:navbar-expand" aria-label="Main">
    <a class="brand" href="index.html" aria-label="Format, home page">Format.</a>
    <button class="menu-btn" type="button" data-bs-toggle="drawer" data-bs-target="#navDrawer" aria-controls="navDrawer">
      <span>Menu</span>
      <svg width="28" height="28" viewBox="0 0 28 28" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M3 7h22M3 14h22M3 21h22"/></svg>
    </button>
    <dialog class="drawer drawer-end nav-drawer" tabindex="-1" id="navDrawer" aria-labelledby="navDrawerLabel">
      <div class="drawer-header">
        <p class="drawer-title" id="navDrawerLabel">Menu</p>
        <button class="menu-btn" type="button" data-bs-dismiss="drawer" aria-label="Close menu">
          <svg width="28" height="28" viewBox="0 0 28 28" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="m6 6 16 16M22 6 6 22"/></svg>
        </button>
      </div>
      <div class="drawer-body">
        <ul class="nav navbar-nav">
{ind(chr(10).join(items), 10)}
        </ul>
        <div class="nav-extra">
          <p>Social</p>
{ind(social(), 10)}
        </div>
      </div>
    </dialog>
  </nav>
</header>'''

def intro(title, lead, home=False, h1='', lead_attr=''):
    return f'''<!-- ============ Page title: the office photo under the pink and coral gradient ============ -->
<section class="intro{' intro-home' if home else ''}">
  <picture>
    <source media="(width < 640px)" srcset="img/hero-tall.avif" width="900" height="1200" type="image/avif">
    <source srcset="img/hero-1200.avif 1200w, img/hero.avif 1900w" sizes="100vw" type="image/avif">
    <img class="intro-photo" src="img/hero.jpg" width="1900" height="1200" alt="" fetchpriority="high">
  </picture>
  <div class="intro-text edge">
    <h1{h1}>{title}</h1>
    <p class="intro-lead"{lead_attr}>{lead}</p>
    <p class="watch"><a href="video/format-reel.mp4" data-video="videoBox">Watch the video {icon('play')}</a></p>
  </div>
  <a class="scroll-down" href="#next-section">Scroll down {icon('down')}</a>
</section>'''

VIDEO = f'''<!-- ============ Video window, opened by "Watch the video" ============ -->
<dialog class="dialog media-box" id="videoBox" aria-labelledby="videoTitle">
  <video controls playsinline muted preload="none" width="1280" height="720" poster="video/format-reel.jpg" aria-label="Six projects by Format, one picture each">
    <source src="video/format-reel.mp4" type="video/mp4">
  </video>
  <div class="media-bar">
    <h2 id="videoTitle">Six projects in 20 seconds</h2>
    <p>No sound</p>
    <button type="button" aria-label="Close" data-bs-dismiss="dialog">{icon('close')}</button>
  </div>
</dialog>'''

LIGHTBOX = f'''<!-- ============ Large picture view, opened by the project pictures ============ -->
<dialog class="dialog media-box" id="lightbox" aria-labelledby="lightboxTitle">
  <picture>
    <source data-lightbox-avif type="image/avif">
    <img src="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='4' height='3'/%3E" width="1400" height="1050" alt="" draggable="false" data-lightbox-img>
  </picture>
  <div class="media-bar">
    <h2 id="lightboxTitle" data-lightbox-title>Pictures</h2>
    <p aria-live="polite" data-lightbox-count></p>
    <button type="button" aria-label="Previous picture" data-lightbox-prev>{icon('left')}</button>
    <button type="button" aria-label="Next picture" data-lightbox-next>{icon('right')}</button>
    <button type="button" aria-label="Close" data-bs-dismiss="dialog">{icon('close')}</button>
  </div>
</dialog>'''

def small_item(href, pic, title, text, extra=''):
    return f'''<li>
  <a href="{href}">
    <picture><source srcset="img/{pic}-800.avif" type="image/avif"><img src="img/{pic}-800.jpg" width="800" height="600" alt="" loading="lazy"></picture>
    <div>
      <h3>{title}</h3>
      <p>{text}</p>
{ind(extra, 6) if extra else ''}
    </div>
  </a>
</li>'''.replace('\n\n', '\n')

def footer():
    pop = '\n'.join(small_item(f'products.html#{i}', PR[i]['pic'], PR[i]['name'], PR[i]['short'], stars(PR[i]['stars'])) for i in ('corner-buildings', 'shades-of-pink', 'painted-houses'))
    posts = '\n'.join(small_item(f'portfolio-single.html?project={i}', P[i]['pics'][n][0], t, s) for i, n, t, s in [
        ('beautiful-office', 1, 'A room without lamps', 'Photographing Whitewall in plain daylight'),
        ('blue-water', 2, 'A week in the water', 'What the regulars at Halden taught us'),
        ('prominent-building', 1, 'Three times of day', 'One building, seen from the pavement')])
    return f'''<!-- ============ Footer ============ -->
<footer class="site-footer">
  <div class="wrap">
    <div class="footer-cols">
      <div class="footer-first">
        <div>
          <h2>About Format</h2>
          <p>Format is a creative agency with offices in London and New York and a small one in Sydney. We design websites, take photographs and help firms decide what to say first.</p>
          <p>{more('about.html', 'Format')}</p>
        </div>
        <div>
          <h2>Connect With Us</h2>
          <!-- Put the addresses of your own profiles here -->
{ind(social(), 10)}
        </div>
      </div>
      <div>
        <h2>Popular Products</h2>
        <ul class="small-list">
{ind(pop, 10)}
        </ul>
      </div>
      <div>
        <h2>Recent Posts</h2>
        <ul class="small-list">
{ind(posts, 10)}
        </ul>
      </div>
    </div>
    <div class="footer-end">
      <p>&copy; <span data-year>2026</span> Format. All rights reserved.<br>Designed by <a href="https://uicookies.com/">uicookies.com</a>. Demo images: Unsplash</p>
      <p><a class="to-top" href="#top">Back to top</a></p>
    </div>
  </div>
</footer>'''

def together(label='Contact Us', href='contact.html'):
    return f'''<!-- ============ Invitation on the gradient ============ -->
<section class="section band band-center">
  <div class="wrap">
    <h2>Let’s Work Together</h2>
    <p class="lead">Tell us what you are planning and when it has to be ready. We answer within one working day, also when the answer is that somebody else would do it better.</p>
    <p class="section-action"><a class="btn-outline theme-inverse btn-wide" href="{href}">{label}</a></p>
  </div>
</section>'''

def page(name, title, desc, body, extra=''):
    dialogs = VIDEO + ('\n\n' + extra if extra else '')
    (HERE / name).write_text(f'''<!doctype html>
<html lang="en" data-bs-theme="light">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <meta name="theme-color" content="#e8409a">
  <link rel="icon" href="{FAVICON}">
  <link rel="preload" as="font" type="font/woff2" href="assets/fonts/rubik-latin-wght-normal.woff2" crossorigin>
  <!-- Bootstrap 6, bundled in assets/vendor/bootstrap6. The import map tells the scripts where to find it. -->
  <link rel="stylesheet" href="assets/vendor/bootstrap6/css/bootstrap.min.css">
  <script type="importmap">{{"imports": {{"bootstrap": "./assets/vendor/bootstrap6/js/bootstrap.bundle.min.js"}}}}</script>
  <link rel="stylesheet" href="assets/css/base.css">
  <link rel="stylesheet" href="assets/css/style.css">
</head>
<body>
  <a class="skip visually-hidden-focusable btn-solid theme-primary" href="#main">Skip to main content</a>

{ind(header(name), 2)}

  <main id="main">
{ind(body, 4)}
  </main>

{ind(footer(), 2)}

{ind(dialogs, 2)}

  <script type="module" src="assets/js/main.js"></script>
</body>
</html>
''')

# ---------------------------------------------------------------- blocks

def tile(p, n):
    pic, w, alt = p['pics'][n]
    return f'''<a class="tile" href="portfolio-single.html?project={p['id']}">
{ind(picture(pic, w, round(w * .75), alt, '(width < 640px) 100vw, (width < 992px) 50vw, 34vw'), 2)}
  <div class="tile-text">
    <h2>{p['name']}</h2>
    <p>{p['kind']}</p>
  </div>
</a>'''

def tiles(rows):
    return f'''<!-- ============ Project pictures, edge to edge ============ -->
<section class="tiles" id="next-section" aria-label="Projects">
{ind(chr(10).join(tile(P[i], n) for i, n in rows), 2)}
</section>'''

ALL = [p['id'] for p in PROJECTS]

def product(p, tag='h3', anchor=False):
    href = f'contact.html?product={p["id"]}' if anchor else f'products.html#{p["id"]}'
    return f'''<article class="product"{f' id="{p["id"]}"' if anchor else ''}>
  <a class="product-photo" href="{href}" tabindex="-1" aria-hidden="true">
{ind(picture(p['pic'], 1400, 1050, '', '(width < 640px) 92vw, (width < 992px) 46vw, 24rem'), 4)}
  </a>
  <div class="product-text">
    <{tag}><a href="{href}">{p['name']}</a></{tag}>
    <p>{p['text']} The set costs ${p['price']}.</p>
{ind(stars(p['stars']), 4)}
    <div class="votes" data-votes="{p['id']}">
      <button type="button" data-vote="up" aria-pressed="false">{icon('up-thumb')}<span class="visually-hidden">Like {p['name']}: </span><span data-count>{p['up']}</span></button>
      <button type="button" data-vote="down" aria-pressed="false">{icon('down-thumb')}<span class="visually-hidden">Dislike {p['name']}: </span><span data-count>{p['down']}</span></button>
    </div>
  </div>
</article>'''

def service(i, title, text, items):
    rows = '\n'.join(f'<li>{icon("dot")}{t}</li>' for t in items)
    return f'''<div class="service">
  {icon(i)}
  <h3>{title}</h3>
  <p>{text}</p>
  <ul>
{ind(rows, 4)}
  </ul>
</div>'''

def benefit(i, title, text, href, about):
    return f'''<div class="benefit">
  <h3>{icon(i)}<span>{title}</span></h3>
  <p>{text}</p>
  <p>{more(href, about)}</p>
</div>'''

# ---------------------------------------------------------------- index.html

SERVICES = [
    ('tools', 'Interface Design', 'Screens that need no manual. We draw every state of a page, also the empty one and the one with the error, before anybody writes code.',
     ['Websites and online shops', 'Design systems', 'Photography and film']),
    ('desktop', 'User Experience', 'We watch five people use your website and write down where they stop. Those five places are the first things we repair.',
     ['Interviews and tests', 'Page structure', 'Accessibility review']),
    ('bulb', 'Product Strategy', 'Two days with your team, one wall and a lot of paper. At the end you know what to build first and what to leave out.',
     ['Two-day workshop', 'Clickable prototype', 'Plan with costs'])]

BENEFITS = [
    ('heart', 'We bring emotion', 'Visitors decide in seconds whether a page feels right. We start with one picture that carries the mood, and everything else follows from it.', 'portfolio-single.html?project=pink-lips', 'pictures that carry a mood'),
    ('rocket', 'We guide companies', 'Your first website or your fifth: we tell you what comes next, who has to decide it and how long it takes. You always talk to the same person.', 'about.html', 'the people who guide you'),
    ('image', 'We design the extraordinary', 'The first idea is usually the one everybody has. We put it aside and keep drawing until the third or the fourth, then show you both.', 'portfolio.html', 'our portfolio'),
    ('briefcase', 'We respect the budget', 'You get one price before we start, and it stays. If you want more on the way, we first say what that costs.', 'contact.html?about=price', 'prices'),
    ('chat', 'We speak plainly', 'No long presentations. Every Friday you see the work as it is and tell us what is wrong with it, in words everybody understands.', 'about.html#team', 'the team'),
    ('palette', 'We keep colours true', 'We check colours on paper, on cheap screens and in the sun, so that your red is the same red on the box and on the phone.', 'portfolio-single.html?project=orange-window', 'the Linden colour chart')]

page('index.html', 'Format | Creative agency in London and New York',
     'Format is a creative agency in London and New York. We design websites, take the photographs for them and help companies decide what to build first.',
     f'''{intro('We’re a creative agency based in London and New&nbsp;York', 'We design websites, take the photographs for them and stay until both do their job.', home=True)}

{tiles([(i, 0) for i in ALL])}

<!-- ============ Services: three white boxes ============ -->
<section class="section" id="services">
  <div class="wrap">
    <div class="section-head">
      <h2>Our Services</h2>
      <p class="lead">Three things we do ourselves, from the first sketch to the last check. You can book one of them or all three.</p>
    </div>
    <div class="cols-3">
{ind(chr(10).join(service(*s) for s in SERVICES), 6)}
    </div>
    <p class="section-action"><a class="btn-solid theme-primary btn-wide" href="contact.html?about=services">Ask About a Service</a></p>
  </div>
</section>

<!-- ============ Three products on the gradient ============ -->
<section class="section band" id="products">
  <div class="wrap">
    <div class="section-head">
      <h2>Our Product</h2>
      <p class="lead">Every shoot leaves more good pictures than the client needs. With their permission we sell the rest as sets, for websites and for print.</p>
    </div>
    <div class="cols-3">
{ind(chr(10).join(product(p) for p in PRODUCTS[:3]), 6)}
    </div>
    <p class="section-action"><a class="btn-outline theme-inverse btn-wide" href="products.html">View All Products</a></p>
  </div>
</section>

<!-- ============ Six short texts with icons ============ -->
<section class="section section-grey" id="benefits">
  <div class="wrap">
    <div class="section-head section-head-center">
      <h2>More Benefits</h2>
      <p class="lead">Six habits that our clients mention when somebody asks them how it was to work with us.</p>
    </div>
    <div class="cols-3 benefits">
{ind(chr(10).join(benefit(*b) for b in BENEFITS), 6)}
    </div>
  </div>
</section>''')

# ---------------------------------------------------------------- portfolio.html

page('portfolio.html', 'Portfolio | Format',
     'Work by the creative agency Format: websites, photographs, signs and packaging for meeting rooms, swimming pools, property, cosmetics, paint and clothing.',
     f'''{intro('Portfolio', 'Six clients, from a swimming pool to a paint maker. Choose a picture to read how it came about.')}

{tiles([(i, 0) for i in ALL] + [(i, 1) for i in ALL])}

{together()}''')

# ---------------------------------------------------------------- portfolio-single.html

def project(p, first):
    pics = '\n'.join(f'''<a href="img/{n}.jpg" data-avif="img/{n}.avif" data-lightbox="{p['name']}">
{ind(picture(n, w, round(w * .75), alt, '(width < 992px) 92vw, 56rem'), 2)}
</a>''' for n, w, alt in p['pics'])
    text = '\n'.join(f'<p>{t}</p>' for t in p['text'])
    article = f'''<article class="project" data-project="{p['id']}" data-title="{p['name']}" data-lead="{p['lead']}">
  <div class="project-text">
    <h2>Description</h2>
{ind(text, 4)}
    <h3>Role</h3>
    <p>{'<br>'.join(p['role'])}</p>
    <h3>Client</h3>
    <p>{p['client']}</p>
    <!-- Put the address of the client here -->
    <p class="project-link"><a class="btn-solid theme-primary btn-normal" href="https://example.com/">Visit Website</a></p>
  </div>
  <div class="project-photos">
{ind(pics, 4)}
  </div>
</article>'''
    return article if first else f'<template>\n{ind(article, 2)}\n</template>'

first = P['prominent-building']
page('portfolio-single.html', f'{first["name"]} | Format',
     'How the work came about: photographs, description, role and client of six projects by the creative agency Format in London and New York.',
     f'''{intro(first['name'], first['lead'], h1=' data-project-title', lead_attr=' data-project-lead')}

<!-- ============ One project shows, the others wait in <template> elements.
     portfolio-single.html?project=pink-lips opens the one with that name. ============ -->
<section class="section" id="next-section">
  <div class="wrap">
{ind(chr(10).join(project(p, p is first) for p in [first] + [x for x in PROJECTS if x is not first]), 4)}
  </div>
</section>

{together()}''', LIGHTBOX)

# ---------------------------------------------------------------- products.html

page('products.html', 'Products: photo sets for web and print | Format',
     'Six sets of photographs from our own shoots: bright rooms, blue water, corner buildings, shades of pink, painted houses and mountains, from $45 a set.',
     f'''{intro('Products', 'Photographs from our own shoots, sold as sets for websites and print. You pay once and use them for as long as you like.')}

<!-- ============ Six products ============ -->
<section class="section" id="next-section" aria-label="Photo sets">
  <div class="wrap">
    <div class="cols-3">
{ind(chr(10).join(product(p, 'h2', True) for p in PRODUCTS), 6)}
    </div>
  </div>
</section>

{together()}''')

# ---------------------------------------------------------------- about.html

team = '\n'.join(f'''<li>
  <picture><source srcset="img/{n}.avif" type="image/avif"><img src="img/{n}.jpg" width="640" height="640" alt="{alt}" loading="lazy"></picture>
  <h3>{name}</h3>
  <p>{role}</p>
</li>''' for n, name, role, alt in TEAM)

page('about.html', 'About | Format',
     'Format began in London in 2011 with two desks and a camera. Today nineteen people work in London, New York and Sydney. Meet four of them.',
     f'''{intro('About', 'Nineteen people in three cities who would rather show you something than present it.')}

<!-- ============ History ============ -->
<section class="section" id="next-section">
  <div class="wrap">
    <div class="section-head">
      <h2>Our History</h2>
      <p class="lead">Format began in 2011 with two desks, one camera and a client who needed both a website and somebody to photograph its chairs.</p>
    </div>
    <div class="history-photo">
{ind(picture('studio', 1600, 842, 'Long wooden desks with screens, lamps and a small plant in a room with tall windows', '(width < 1300px) 92vw, 75rem', 900), 6)}
    </div>
    <div class="cols-2">
      <p>The chairs sold, and the two of us stayed together. For five years we shared a hall in south London with a frame maker, and we still go there when a project needs a hammer. In 2016 a client moved to New York and asked us to come along. We went for three months and are still there, on the third floor of an old rope store in Brooklyn.</p>
      <p>In 2021 a desk in Sydney was added, so that somebody is awake when a shop breaks at night. Today we are nineteen. We take on about twelve projects a year, and most of them come from people we have worked with before.</p>
    </div>
  </div>
</section>

<!-- ============ Team ============ -->
<section class="section section-line" id="team">
  <div class="wrap">
    <div class="section-head">
      <h2>The Team</h2>
      <p class="lead">Four of the nineteen. One of them will answer your first message and stay with you until the end.</p>
    </div>
    <ul class="team">
{ind(team, 6)}
    </ul>
  </div>
</section>

{together()}''')

# ---------------------------------------------------------------- contact.html

offices = '\n'.join(f'''<div>
  <h2>{o['name']}</h2>
  <ul class="office">
    <li>{icon('pin')}<span>{o['address']}</span></li>
    <li>{icon('mail')}<a href="mailto:{o['mail']}">{o['mail']}</a></li>
    <li>{icon('phone')}<a href="tel:{o['tel']}">{o['phone']}</a></li>
  </ul>
</div>''' for o in OFFICES)

page('contact.html', 'Contact | Format',
     'Write to Format or call one of the offices in New York, London and Sydney. We answer every message within one working day.',
     f'''{intro('Contact', 'Tell us what you are planning. A person reads every message and answers within one working day.')}

<!-- ============ Contact form and offices ============ -->
<section class="section" id="next-section">
  <div class="wrap">
    <form class="contact-form" aria-label="Contact" data-demo-form="Demo: nothing was sent." data-bs-validate novalidate>
      <div>
        <label class="form-label" for="name">Full Name</label>
        <input type="text" class="form-control" id="name" name="name" autocomplete="name" required aria-describedby="nameError">
        <div class="invalid-feedback" id="nameError">Please enter your name.</div>
      </div>
      <div>
        <label class="form-label" for="email">Email</label>
        <input type="email" class="form-control" id="email" name="email" autocomplete="email" required aria-describedby="emailError">
        <div class="invalid-feedback" id="emailError">Please enter an email address such as name@example.com.</div>
      </div>
      <div>
        <label class="form-label" for="subject">Subject</label>
        <input type="text" class="form-control" id="subject" name="subject" required aria-describedby="subjectError">
        <div class="invalid-feedback" id="subjectError">Please say in a few words what it is about.</div>
      </div>
      <div>
        <label class="form-label" for="message">Message</label>
        <textarea class="form-control" id="message" name="message" rows="8" required aria-describedby="messageError"></textarea>
        <div class="invalid-feedback" id="messageError">Please write a short message.</div>
      </div>
      <button class="btn-solid theme-primary btn-normal" type="submit" id="submit">Send Message</button>
      <p class="form-done" role="status" data-form-done></p>
    </form>

    <div class="cols-3 offices" id="offices">
{ind(offices, 6)}
    </div>
  </div>
</section>

{together('Write an Email', 'mailto:hello@example.com')}''')

# ---------------------------------------------------------------- 404.html

page('404.html', 'Page not found | Format',
     'This page does not exist or has moved. Go back to the start page of Format, look at the portfolio or write to us.',
     f'''{intro('Page not found', 'This address leads nowhere. Perhaps the page has moved, or a letter is missing.')}

<!-- ============ Ways out ============ -->
<section class="section" id="next-section">
  <div class="wrap section-head-center">
    <h2>Where to go from here</h2>
    <p class="lead">The start page shows everything we do, and the portfolio shows how it turned out.</p>
    <p class="section-action"><a class="btn-solid theme-primary btn-wide" href="index.html">Go to the Start Page</a></p>
  </div>
</section>''')
