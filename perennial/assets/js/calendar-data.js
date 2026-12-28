/*
 * The campaign calendar: twelve entries for each trade, January to December.
 *
 *   [topic, note, goes out on, weeks of work before that]
 *
 * "Goes out on" is a day of that month, or a rule for a day that moves:
 *   'mothers-10'  ten days before Mother's Day (UK: fourth Sunday of Lent)
 *   'fathers-12'  twelve days before Father's Day (third Sunday of June)
 */
export const TRADES = {
  'garden-shop': {
    name: 'Garden shop',
    months: [
      ['Seed potatoes and onion sets', 'Sort them by when you eat them, not by variety. One table, one sign.', 16, 5],
      ['Last call for bare roots', 'The season ends in March. Give the date of the last delivery and mean it.', 8, 3],
      ['Mother’s Day plants that outlive a bouquet', 'Three gifts at three prices, each with a care card in the pot.', 'mothers-10', 7],
      ['The first warm weekend', 'Write it early. Send it on the Thursday the forecast turns.', 15, 4],
      ['Hanging baskets, made while you wait', 'Half-hour places on two Saturdays, booked by phone or online.', 5, 6],
      ['The sharpening bench', 'Bring your secateurs for Father’s Day. Good tools stand next to the bench.', 'fathers-12', 5],
      ['Watering while people are away', 'A one-page checklist, with drip trays and big pots beside it.', 4, 3],
      ['Plants for a first room', 'Ten plants that forgive, all under £12, before students leave home.', 18, 5],
      ['Bulbs that go in now', 'A map of a border on the wall. Customers buy the drawing.', 5, 7],
      ['Plant a tree, choose the hole first', 'A Saturday talk, then delivery with planting for those who want it.', 10, 6],
      ['Wreath evenings', 'Twelve places a night. Open the booking before the wreaths are in the shop.', 2, 8],
      ['Gift cards and opening hours', 'The two things people look up in December. Put them first.', 8, 5]
    ]
  },
  bakery: {
    name: 'Bakery',
    months: [
      ['Bread by subscription', 'One loaf, one day, paid by the month. January is when people sign up.', 12, 6],
      ['Valentine boxes, ordered ahead', 'Pick-up only and a clear last order day, so nothing is baked on hope.', 3, 5],
      ['Mother’s Day tea for two', 'One box, one price. Photograph it on a kitchen table, not in the shop.', 'mothers-12', 6],
      ['A Saturday bread course', 'Six places at the bench. People who bake at home still buy your bread.', 12, 7],
      ['Picnic loaves', 'Filled, wrapped, ordered by Thursday noon for the bank holidays.', 4, 4],
      ['Wedding cakes for next year', 'A tasting day by appointment. Couples decide a year ahead.', 10, 8],
      ['The freezer shelf', 'Unbaked rolls and pastry for people who are home at odd hours.', 6, 3],
      ['Packed lunches before term starts', 'A roll that survives a school bag, sold in tens.', 20, 5],
      ['The harvest loaf', 'Name the farm and the field. One loaf, four weeks, then it is gone.', 14, 5],
      ['Christmas cake, stirred now', 'Show the tins. Take a deposit and a name for each.', 12, 7],
      ['Christmas orders open', 'One form for everything, with pick-up times of fifteen minutes.', 5, 9],
      ['Last order day, and what is left', 'Two short emails. The second one sells the extra baking.', 6, 4]
    ]
  },
  vineyard: {
    name: 'Vineyard',
    months: [
      ['A pruning walk', 'Cold, short and free, for people on your list. Hot juice at the end.', 16, 5],
      ['The last bottles of a year', 'A case offer with the number that is left, and no more after it.', 10, 5],
      ['A tasting for Mother’s Day', 'Four glasses and a plate, eleven in the morning, booked in pairs.', 'mothers-21', 7],
      ['The cellar door opens again', 'New hours on every sign, map and page on the same day.', 8, 8],
      ['Tour tickets for the summer', 'All dates at once. The first forty places cost a little less.', 6, 7],
      ['The new rosé', 'One bottle, one photograph, one page. Trade customers hear first.', 3, 9],
      ['Evenings among the vines', 'Three Fridays with a food van. Say what happens if it rains.', 2, 7],
      ['Sign up to pick', 'Shifts, lunch and what to wear. Your pickers bring their friends.', 10, 6],
      ['The harvest diary', 'One photograph and three lines each day. Write the frame of it now.', 8, 6],
      ['First look at the vintage', 'A letter from the winemaker: what the summer did, in plain words.', 20, 5],
      ['Gift cases with a posting date', 'Three cases, three prices, and the last day for the post on each.', 3, 9],
      ['Vouchers up to Christmas Eve', 'For the late ones: a tour voucher that arrives by email.', 10, 5]
    ]
  },
  florist: {
    name: 'Florist',
    months: [
      ['Weekly flowers for offices', 'One vase at the front desk, changed on Mondays. Offer a free first week.', 11, 5],
      ['Valentine orders, with a cut-off', 'Three sizes. Orders close on the twelfth, and you keep to it.', 1, 6],
      ['Mother’s Day: two bunches, one vase', 'Fewer choices sell faster. Show the size next to a hand.', 'mothers-14', 6],
      ['Wedding open evening', 'Real tables, real prices on cards. Couples book for next year.', 14, 8],
      ['The peony weeks', 'They last a month. Tell the list on the morning the first ones open.', 12, 5],
      ['Posies for teachers', 'Twenty small jars by the till, and an order form for whole classes.', 24, 4],
      ['Cut-your-own mornings', 'Two hours in the field, scissors lent, a bucket to take home.', 7, 6],
      ['A dried flower course', 'What to pick now so that it lasts until spring.', 15, 6],
      ['Dahlias at their best', 'One photograph of every colour you have, with its name.', 3, 4],
      ['Wreath workshops open', 'Your list books two days before everybody else.', 15, 7],
      ['Doors and tables for December', 'A price for a door, a price for a table. Fitting included.', 9, 6],
      ['Mistletoe and delivery days', 'A map with streets and days answers most phone calls.', 4, 5]
    ]
  },
  cheese: {
    name: 'Cheese maker',
    months: [
      ['The end of the cheeseboard', 'Three recipes for what is left in the fridge, and one cheese to add.', 8, 3],
      ['Toast weather', 'A melting blend, grated and bagged, with the recipe on the label.', 9, 4],
      ['First milk of spring', 'The herd goes out. Say what that does to the taste.', 18, 6],
      ['Fresh curd by the week', 'It keeps for six days, so sell it as an appointment.', 14, 5],
      ['Open dairy day', 'Boots, a tour every hour, and a slice at the end. Book the car park first.', 12, 9],
      ['A picnic box for two', 'Two cheeses, crackers and a knife that may be lost.', 4, 5],
      ['Show season', 'A list of the shows where people can taste, and what is new this year.', 3, 6],
      ['Cheese and plums', 'Share a table with a fruit grower. Two lists, one letter.', 19, 5],
      ['Whole wheels, reserved by name', 'A wheel ripens until December with the customer’s name on it.', 15, 7],
      ['Priced by the slice', 'People buy what they can picture. Show 100, 200 and 400 grams.', 13, 4],
      ['Christmas boxes open', 'Three boxes. Say the posting day and the last day to order on each.', 2, 10],
      ['The last posting day', 'One date, large, everywhere. Then collection from the dairy only.', 5, 4]
    ]
  }
}
