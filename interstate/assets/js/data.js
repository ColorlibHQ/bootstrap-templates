/* Cities, rates, terminals and jobs for the scripts. The pages show the same numbers as text: change both. */
export const cities = {
  "atl": {
    "name": "Atlanta",
    "st": "GA",
    "lat": 33.75,
    "lon": -84.39,
    "x": 711.9,
    "y": 388.9
  },
  "clt": {
    "name": "Charlotte",
    "st": "NC",
    "lat": 35.23,
    "lon": -80.84,
    "x": 771.0,
    "y": 347.1
  },
  "chi": {
    "name": "Chicago",
    "st": "IL",
    "lat": 41.88,
    "lon": -87.63,
    "x": 637.0,
    "y": 214.0
  },
  "col": {
    "name": "Columbus",
    "st": "OH",
    "lat": 39.96,
    "lon": -83.0,
    "x": 718.2,
    "y": 248.0
  },
  "dal": {
    "name": "Dallas",
    "st": "TX",
    "lat": 32.78,
    "lon": -96.8,
    "x": 485.2,
    "y": 423.4
  },
  "den": {
    "name": "Denver",
    "st": "CO",
    "lat": 39.74,
    "lon": -104.99,
    "x": 348.4,
    "y": 260.7
  },
  "hou": {
    "name": "Houston",
    "st": "TX",
    "lat": 29.76,
    "lon": -95.37,
    "x": 512.1,
    "y": 490.6
  },
  "kc": {
    "name": "Kansas City",
    "st": "MO",
    "lat": 39.1,
    "lon": -94.58,
    "x": 524.2,
    "y": 282.0
  },
  "lax": {
    "name": "Los Angeles",
    "st": "CA",
    "lat": 34.05,
    "lon": -118.24,
    "x": 98.3,
    "y": 347.9
  },
  "mem": {
    "name": "Memphis",
    "st": "TN",
    "lat": 35.15,
    "lon": -90.05,
    "x": 606.8,
    "y": 367.2
  },
  "ewr": {
    "name": "Newark",
    "st": "NJ",
    "lat": 40.74,
    "lon": -74.17,
    "x": 860.3,
    "y": 203.9
  },
  "phx": {
    "name": "Phoenix",
    "st": "AZ",
    "lat": 33.45,
    "lon": -112.07,
    "x": 206.2,
    "y": 383.7
  },
  "slc": {
    "name": "Salt Lake City",
    "st": "UT",
    "lat": 40.76,
    "lon": -111.89,
    "x": 236.7,
    "y": 223.0
  },
  "sea": {
    "name": "Seattle",
    "st": "WA",
    "lat": 47.61,
    "lon": -122.33,
    "x": 108.9,
    "y": 38.3
  }
}

export const equipment = {
  "van": {
    "name": "Dry van",
    "rate": 2.3,
    "max": 44000
  },
  "reefer": {
    "name": "Reefer",
    "rate": 2.75,
    "max": 42500
  },
  "flatbed": {
    "name": "Flatbed",
    "rate": 2.95,
    "max": 47000
  }
}

export const rate = {
  "roadFactor": 1.17,
  "heavyFrom": 35000,
  "heavyRate": 0.12,
  "minimum": 850,
  "spread": 0.08,
  "partialUnder": 10000,
  "mphFast": 55,
  "mphSlow": 47,
  "driveHours": 11,
  "restHours": 10,
  "breakAfter": 8,
  "breakHours": 0.5,
  "pickupHour": 12,
  "dockCloses": 16
}

export const air = {
  "next": {
    "name": "Next day",
    "rate": 2.1
  },
  "two": {
    "name": "Two day",
    "rate": 1.45
  },
  "eco": {
    "name": "Three to five days",
    "rate": 0.95
  }
}

export const airRules = {
  "divisor": 194,
  "minimum": 180
}

export const fees = [
  [
    50,
    28
  ],
  [
    100,
    22
  ],
  [
    null,
    17
  ]
]

export const crew = {
  "2": 165,
  "3": 225,
  "4": 290
}

export const homes = {
  "studio": {
    "name": "Studio",
    "lb": 2000,
    "crew": 2,
    "hours": [
      3,
      4
    ]
  },
  "one": {
    "name": "1 bedroom",
    "lb": 3500,
    "crew": 2,
    "hours": [
      4,
      6
    ]
  },
  "two": {
    "name": "2 bedrooms",
    "lb": 5500,
    "crew": 3,
    "hours": [
      5,
      7
    ]
  },
  "three": {
    "name": "3 bedrooms",
    "lb": 8000,
    "crew": 4,
    "hours": [
      7,
      9
    ]
  },
  "four": {
    "name": "4 bedrooms",
    "lb": 11000,
    "crew": 4,
    "hours": [
      9,
      11
    ]
  },
  "office": {
    "name": "Office, 10 desks",
    "lb": 4500,
    "crew": 3,
    "hours": [
      4,
      6
    ]
  }
}

export const signStops = {
  "kc": [
    "chi",
    "dal",
    "den",
    "atl",
    "ewr",
    "lax"
  ],
  "col": [
    "chi",
    "clt",
    "ewr",
    "atl",
    "kc",
    "hou"
  ],
  "dal": [
    "hou",
    "mem",
    "atl",
    "chi",
    "phx",
    "ewr"
  ],
  "slc": [
    "den",
    "lax",
    "phx",
    "sea",
    "kc",
    "chi"
  ]
}

export const terminals = {
  "kc": {
    "city": "Kansas City",
    "st": "MO",
    "phone": "(816) 555-0140"
  },
  "col": {
    "city": "Columbus",
    "st": "OH",
    "phone": "(614) 555-0162"
  },
  "dal": {
    "city": "Dallas",
    "st": "TX",
    "phone": "(214) 555-0118"
  },
  "slc": {
    "city": "Salt Lake City",
    "st": "UT",
    "phone": "(801) 555-0175"
  }
}

export const jobs = [
  {
    "id": "regional-kc",
    "title": "Regional dry van driver",
    "at": "kc",
    "role": "Driver",
    "pay": "62 cents a mile",
    "home": "Home every weekend",
    "intro": "You run dry van freight from Kansas City to Chicago, Dallas, Memphis and Denver, and you sleep in your own bed from Friday night to Sunday night. The average week is 2,150 miles.",
    "does": [
      "Drive an assigned tractor, not a different one each week",
      "Do a walk-around at the start and end of each shift, and write up what you find",
      "Send photos of the signed delivery papers before you leave the dock",
      "Call dispatch when you are going to be late, before you are late"
    ],
    "needs": [
      "Class A CDL and a current medical card",
      "One year of tractor-trailer work in the last three",
      "No more than two moving violations in three years"
    ]
  },
  {
    "id": "reefer-dal",
    "title": "Reefer driver",
    "at": "dal",
    "role": "Driver",
    "pay": "66 cents a mile",
    "home": "Out 10 days, home 3",
    "intro": "You haul produce, dairy and frozen food out of Dallas, mostly to Chicago, Atlanta and Columbus. Loads are pre-cooled before you hook up, and the wash-out bay is in our yard.",
    "does": [
      "Check and note the box temperature at pickup, every stop and delivery",
      "Refuse a load that is warmer than its papers say, and call us",
      "Keep the reefer unit fuelled",
      "Plan your rest so that early-morning appointments work"
    ],
    "needs": [
      "Class A CDL and a current medical card",
      "Six months with refrigerated freight",
      "Comfortable with night driving"
    ]
  },
  {
    "id": "flatbed-slc",
    "title": "Flatbed driver",
    "at": "slc",
    "role": "Driver",
    "pay": "70 cents a mile, plus $60 for each tarped load",
    "home": "Home every weekend",
    "intro": "You move steel, lumber and machinery from Salt Lake City across the mountain states. The work is heavier than van freight and it pays more for that reason.",
    "does": [
      "Secure and tarp your own loads",
      "Stop and check straps within the first 50 miles",
      "Chain up when the pass requires it",
      "Talk to crane and forklift crews on site"
    ],
    "needs": [
      "Class A CDL and a current medical card",
      "One year of flatbed work, or our five-day securement course",
      "Able to lift a 70 lb tarp"
    ]
  },
  {
    "id": "local-col",
    "title": "Local city driver",
    "at": "col",
    "role": "Driver",
    "pay": "$29.50 an hour",
    "home": "Home every night",
    "intro": "You make eight to twelve stops a day in and around Columbus, and you bring ocean containers from the rail yard to our cross-dock.",
    "does": [
      "Run a day cab on a planned route, starting at 5:30 am",
      "Use a liftgate and a pallet jack",
      "Collect signatures and photos at each stop"
    ],
    "needs": [
      "Class A CDL and a current medical card",
      "Patience for tight docks and city traffic"
    ]
  },
  {
    "id": "dispatch-kc",
    "title": "Night dispatcher",
    "at": "kc",
    "role": "Office",
    "pay": "$58,000 to $66,000 a year",
    "home": "Four nights on, three off",
    "intro": "From 6 pm to 6 am you are the voice that 40 to 60 drivers and a few worried customers hear. You work next to Daniela Reyes, who runs the night desk.",
    "does": [
      "Find a way round closed roads and tell the customer before they ask",
      "Match drivers with hours left to the loads that need them",
      "Hand over to the day desk in writing"
    ],
    "needs": [
      "Two years in dispatch, a call center or emergency services",
      "Clear English on the phone; Spanish helps",
      "Calm at 3 am"
    ]
  },
  {
    "id": "diesel-kc",
    "title": "Diesel technician",
    "at": "kc",
    "role": "Shop",
    "pay": "$31 to $39 an hour",
    "home": "Day or evening shift",
    "intro": "Our main shop looks after 148 tractors. You get a bay of your own, a paid tool allowance of $1,200 a year and a foreman who still turns wrenches.",
    "does": [
      "Scheduled service, brakes, engines and electrical faults",
      "Annual inspections",
      "Help drivers by phone when something fails on the road"
    ],
    "needs": [
      "Three years on heavy trucks",
      "Your own hand tools",
      "Inspector qualification, or willing to earn it in the first year"
    ]
  },
  {
    "id": "trailer-dal",
    "title": "Trailer and reefer technician",
    "at": "dal",
    "role": "Shop",
    "pay": "$29 to $36 an hour",
    "home": "Monday to Friday",
    "intro": "You keep trailers on the road and refrigeration units cold. Dallas looks after all 104 of our reefers.",
    "does": [
      "Service refrigeration units and trace leaks",
      "Repair floors, doors, lights and landing gear",
      "Test every unit before the summer season"
    ],
    "needs": [
      "Two years with trailers or refrigeration",
      "Certificate for handling refrigerants"
    ]
  },
  {
    "id": "dock-col",
    "title": "Dock and forklift operator",
    "at": "col",
    "role": "Warehouse",
    "pay": "$21.50 an hour",
    "home": "Evening shift, 2 pm to 10 pm",
    "intro": "You move freight between trailers at our Columbus cross-dock, 26 doors, about 40 trailers a night.",
    "does": [
      "Load and unload with a stand-up or sit-down forklift",
      "Check counts against the papers and photograph damage",
      "Block and brace mixed loads"
    ],
    "needs": [
      "One year on a forklift",
      "Steel-toe boots; we supply the rest"
    ]
  },
  {
    "id": "rates-slc",
    "title": "Freight rates coordinator",
    "at": "slc",
    "role": "Office",
    "pay": "$52,000 to $60,000 a year",
    "home": "Monday to Friday, days",
    "intro": "You turn the estimate on this website into a firm price, usually within the hour, together with Tomas Lindqvist.",
    "does": [
      "Price lanes and answer customers in plain words",
      "Watch fuel and update the published rates each quarter",
      "Check invoices that a customer has questioned"
    ],
    "needs": [
      "Two years in freight pricing, billing or brokerage",
      "Good with spreadsheets, better with people"
    ]
  }
]
