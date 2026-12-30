"""The questions. Each function builds the text and works out the answer from the same numbers, so
calling it with other numbers gives a new question and the right answer to it.

It returns the text, the answer, and the wrong answers that typical mistakes lead to.
"""
from math import ceil

CANNOT = "cannot be determined"
QUESTIONS = {}


def question(kind: str):
    def add(build):
        QUESTIONS[build.__name__] = (kind, build)
        return build
    return add


def clock(minutes: float) -> str:
    return f"{round(minutes) // 60 % 24:02}:{round(minutes) % 60:02}"


# Several steps

@question("steps")
def bill(total=142.50, tip=12, omar=9.60):
    return (f"Five friends have a restaurant bill of €{total:.2f} and add a {tip}% tip. Omar only had a drink, so he "
            f"pays €{omar:.2f}, and the other four split the rest equally. How much does each of the four pay, in euros?",
            (total * (1 + tip / 100) - omar) / 4,
            {"forgot the tip": (total - omar) / 4, "split by five": (total * (1 + tip / 100) - omar) / 5})


@question("steps")
def phone(first=18, later=27, fee=30):
    return (f"A phone plan costs €{first} a month for the first 6 months and €{later} a month after that, plus a one-off "
            f"connection fee of €{fee}. What is the average cost per month over a 24-month contract, in euros?",
            (6 * first + 18 * later + fee) / 24,
            {"forgot the fee": (6 * first + 18 * later) / 24, "averaged the two prices": (first + later) / 2})


@question("steps")
def bath(size=90, tap=12, leak=3, fixed=4):
    return (f"A {size}-litre bathtub fills at {tap} litres a minute, but the plug lets out {leak} litres a minute. After "
            f"{fixed} minutes, Nora fixes the plug. How many minutes does it take to fill the tub, counted from the start?",
            fixed + (size - fixed * (tap - leak)) / tap,
            {"leak never fixed": size / (tap - leak), "ignored the leak": size / tap,
             "left out the first minutes": (size - fixed * (tap - leak)) / tap})


@question("steps")
def drive(first=150, fast=100, stop=25, second=120, slow=80):
    start, driving = 9 * 60 + 40, first / fast * 60 + second / slow * 60
    return (f"Jonas leaves at {clock(start)}. He drives {first} km at an average of {fast} km/h, takes a {stop}-minute break, "
            f"then drives another {second} km at an average of {slow} km/h. At what time does he arrive?",
            clock(start + driving + stop),
            {"forgot the break": clock(start + driving)})


@question("steps")
def paint(length=5, width=4, height=2.5, openings=5, covers=10):
    walls = 2 * (length + width) * height
    return (f"A room is {length} m long, {width} m wide and {height} m high. The door and window take up {openings} m² of the "
            f"walls. Ida paints the walls, but not the ceiling, with two coats. One litre of paint covers {covers} m². How "
            f"many litres does she need?",
            2 * (walls - openings) / covers,
            {"one coat": (walls - openings) / covers, "forgot door and window": 2 * walls / covers,
             "painted the ceiling": 2 * (walls - openings + length * width) / covers})


@question("steps")
def savings(salary=2400, rent=35):
    after_rent = salary * (1 - rent / 100)
    return (f"Priya earns €{salary} a month. She spends {rent}% of it on rent and a quarter of what is left on food. She saves "
            f"half of what then remains. How many euros does she save in a year?",
            after_rent * 3 / 4 / 2 * 12,
            {"gave one month": after_rent * 3 / 4 / 2,
             "food as a quarter of the salary": (after_rent - salary / 4) / 2 * 12})


@question("steps")
def coat(price=120, up=25, down=30):
    return (f"A shop raises the price of a €{price} coat by {up}%, and later takes {down}% off the new price. Kim buys two of "
            f"these coats at the final price and pays with three €100 notes. How much change does Kim get, in euros?",
            300 - 2 * price * (1 + up / 100) * (1 - down / 100),
            {"added the percentages": 300 - 2 * price * (1 + (up - down) / 100)})


@question("steps")
def commute(use=6.5, price=1.80, distance=22, weeks=10):
    one_way = distance * 5 * weeks * use / 100 * price
    return (f"Alex's car uses {use} litres of petrol per 100 km, and petrol costs €{price:.2f} a litre. Alex drives {distance} "
            f"km to work and {distance} km back, 5 days a week. How much does the petrol for {weeks} weeks cost, in euros?",
            2 * one_way,
            {"one way only": one_way})


@question("steps")
def taxi(start=3.50, per_km=1.90, km=14, night=20):
    return (f"A taxi charges €{start:.2f} to start and €{per_km:.2f} per km. At night, {night}% is added to the whole fare. How "
            f"much does a {km} km trip at night cost, in euros?",
            (start + km * per_km) * (1 + night / 100),
            {"forgot the night rate": start + km * per_km,
             "night rate on the distance only": start + km * per_km * (1 + night / 100)})


@question("steps")
def overtime(wage=14, hours=46, tax=15):
    pay = 40 * wage + (hours - 40) * wage * 1.5
    return (f"Dana earns €{wage} an hour for the first 40 hours of a week, and 50% more for every hour after that. This week, "
            f"Dana works {hours} hours. {tax}% tax is taken off the total. How much is left, in euros?",
            pay * (1 - tax / 100),
            {"no overtime": hours * wage * (1 - tax / 100), "forgot the tax": pay})


@question("steps")
def pool(length=10, width=4, depth=1.5, tap=50):
    minutes = length * width * depth * 1000 / tap
    return (f"A pool is {length} m long, {width} m wide and is filled to a depth of {depth} m. Water runs in at {tap} litres a "
            f"minute. How many hours does it take to fill the empty pool?",
            minutes / 60,
            {"gave the minutes": minutes})


@question("steps")
def muffins(trays=12, cost=54, price=1.50, full=160):
    count = trays * 15
    return (f"A class bakes {trays} trays of 15 muffins. The ingredients cost €{cost} in total. The class sells {full} muffins "
            f"for €{price:.2f} each and all the others for half that price. How much profit does it make, in euros?",
            full * price + (count - full) * price / 2 - cost,
            {"forgot the ingredients": full * price + (count - full) * price / 2, "one price for all": count * price - cost})


@question("steps")
def interest(amount=2000, rate=3):
    return (f"Lea puts €{amount} into a savings account that pays {rate}% interest a year. The interest is added to the account "
            f"at the end of each year. How much is in the account after 2 years, in euros?",
            amount * (1 + rate / 100) ** 2,
            {"no interest on the interest": amount * (1 + 2 * rate / 100)})


@question("steps")
def carpet(length=5.5, width=4, price=24, fitting=85, off=10):
    goods = length * width * price
    return (f"A room of {length} m by {width} m gets a new carpet. The carpet costs €{price} per m², and there is {off}% off the "
            f"carpet, but not off the fitting, which costs €{fitting}. How much is the total, in euros?",
            goods * (1 - off / 100) + fitting,
            {"discount on everything": (goods + fitting) * (1 - off / 100), "forgot the discount": goods + fitting})


@question("steps")
def water(used=34, low=1.50, high=2.25, fixed=12):
    return (f"The first 20 m³ of water cost €{low:.2f} each, and every m³ after that costs €{high:.2f}. There is also a fixed "
            f"charge of €{fixed}. A household uses {used} m³. How much is the bill, in euros?",
            20 * low + (used - 20) * high + fixed,
            {"one price for all": used * high + fixed, "forgot the fixed charge": 20 * low + (used - 20) * high})


@question("steps")
def cinema(ticket=11.50, popcorn=6.80, drink=3.20):
    return (f"Four friends go to the cinema. A ticket costs €{ticket:.2f}. Together they buy 2 popcorns at €{popcorn:.2f} each, "
            f"and everyone has one drink at €{drink:.2f}. They share all costs equally. How much does each friend pay, in euros?",
            (4 * ticket + 2 * popcorn + 4 * drink) / 4,
            {"one drink for all": (4 * ticket + 2 * popcorn + drink) / 4})


@question("steps")
def pounds(euros=300, fee=6, rate=0.85, spent=130.90):
    return (f"Sofia has €{euros}. An exchange office takes a fee of €{fee} from it and changes the rest at {rate} pounds per "
            f"euro. Sofia then spends {spent:.2f} pounds. How many pounds are left?",
            (euros - fee) * rate - spent,
            {"forgot the fee": euros * rate - spent, "forgot the spending": (euros - fee) * rate})


@question("steps")
def roast(weight=2.4, per_kg=45, extra=20, rest=15):
    oven, serve = weight * per_kg + extra, 19 * 60
    return (f"A roast needs {per_kg} minutes in the oven per kg, plus another {extra} minutes. Then it has to rest for {rest} "
            f"minutes outside the oven. A roast of {weight} kg should be served at {clock(serve)}, right after resting. At what "
            f"time must it go into the oven?",
            clock(serve - rest - oven),
            {"forgot the rest": clock(serve - oven), "forgot the extra minutes": clock(serve - rest - weight * per_kg)})


@question("steps")
def lake(distance=18, there=12, back=18):
    return (f"Ravi cycles {distance} km to a lake at {there} km/h and rides the same way back at {back} km/h. What is his average "
            f"speed for the whole ride, in km/h?",
            2 * distance / (distance / there + distance / back),
            {"averaged the two speeds": (there + back) / 2})


@question("steps")
def path(length=12, width=9, price=6):
    return (f"A rectangular lawn is {length} m by {width} m. A path 1 m wide runs all the way around the outside of the lawn, "
            f"corners included. Gravel for the path costs €{price} per m². How much does the gravel cost, in euros?",
            ((length + 2) * (width + 2) - length * width) * price,
            {"forgot the corners": 2 * (length + width) * price,
             "path on two sides only": ((length + 1) * (width + 1) - length * width) * price})


@question("steps")
def printer(price=89, cartridge=24, pages=1700):
    return (f"A printer costs €{price} and comes with a cartridge that prints 200 pages. Every further cartridge costs "
            f"€{cartridge} and prints 300 pages. How much do the printer and the cartridges for {pages} pages cost in total, in "
            f"euros?",
            price + ceil((pages - 200) / 300) * cartridge,
            {"ignored the first cartridge": price + ceil(pages / 300) * cartridge})


@question("steps")
def candle(height=24, burns=1.5, until=15):
    lit = 14 * 60 + 15
    return (f"A candle is {height} cm tall and gets {burns} cm shorter every hour. It is lit at {clock(lit)}. At what time is it "
            f"{until} cm tall?",
            clock(lit + (height - until) / burns * 60),
            {"burned that much away": clock(lit + until / burns * 60)})


@question("steps")
def hens(count=45, box=3.20, feed=38, weeks=4):
    sales = count * 6 / 10 * box
    return (f"Each of a farm's {count} hens lays 6 eggs a week. The eggs are sold in boxes of 10 for €{box:.2f} a box. Feed costs "
            f"€{feed} a week. How much is left after paying for the feed, over {weeks} weeks, in euros?",
            (sales - feed) * weeks,
            {"gave one week": sales - feed, "paid for feed once": sales * weeks - feed})


@question("steps")
def tank(size=50, price=1.76, voucher=5):
    return (f"A car's tank holds {size} litres and is a quarter full. Petrol costs €{price:.2f} a litre. The driver fills the tank "
            f"up and pays with a €{voucher} voucher and cash. How much cash is needed, in euros?",
            size * 3 / 4 * price - voucher,
            {"paid for a full tank": size * price - voucher, "forgot the voucher": size * 3 / 4 * price})


@question("steps")
def shares(total=540, gift=30):
    return (f"Ana, Ben and Cem share €{total} in the ratio 2 to 3 to 4, in that order. Cem then gives €{gift} to Ana. How much does "
            f"Ana have now, in euros?",
            total * 2 / 9 + gift,
            {"forgot the gift": total * 2 / 9, "equal shares": total / 3 + gift})


@question("steps")
def tests(average=72, target=75):
    return (f"After four tests, Mila has an average of {average} points. How many points does Mila need in the fifth test for an "
            f"average of {target} over all five?",
            5 * target - 4 * average,
            {"gave the target": target, "added the difference once": 2 * target - average})


@question("steps")
def bike(price=250, sale=20, card=10, shipping=15):
    reduced = price * (1 - sale / 100) * (1 - card / 100)
    return (f"A €{price} bike is reduced by {sale}%. With a customer card there is another {card}% off the reduced price. Shipping "
            f"costs €{shipping}. How much does the bike cost with the card, including shipping, in euros?",
            reduced + shipping,
            {"added the percentages": price * (1 - (sale + card) / 100) + shipping, "forgot shipping": reduced})


@question("steps")
def battery(level=64, hours=3, until=10):
    rate = (100 - level) / hours
    return (f"A phone's battery goes from 100% to {level}% in {hours} hours. If it goes on at the same rate, how many more hours "
            f"does it take to get down to {until}%?",
            (level - until) / rate,
            {"counted from the start": (100 - until) / rate, "until it is empty": level / rate})


@question("steps")
def packing(boxes=68, eva=8, tim=6):
    start, joins = 9 * 60, 10 * 60 + 30
    left = boxes - eva * (joins - start) / 60
    return (f"Eva packs {eva} boxes an hour and starts at {clock(start)}. Tim packs {tim} boxes an hour and joins her at "
            f"{clock(joins)}. At what time have they packed {boxes} boxes together?",
            clock(joins + left / (eva + tim) * 60),
            {"counted from the start": clock(start + left / (eva + tim) * 60)})


@question("steps")
def rent(now=850, rise=4, utilities=120):
    month = now * (1 + rise / 100) + utilities
    return (f"A flat costs €{now} rent a month, and utilities are another €{utilities} a month. The rent goes up by {rise}%, and "
            f"the utilities stay the same. How much do both cost together in a year after the rise, in euros?",
            12 * month,
            {"raised the utilities too": 12 * (now + utilities) * (1 + rise / 100), "gave one month": month})


@question("steps")
def tiles(length=3.6, height=2, price=1.10):
    return (f"A kitchen wall of {length} m by {height} m is covered completely with square tiles of 20 cm by 20 cm. A tile costs "
            f"€{price:.2f}. How much do the tiles cost, in euros?",
            length * height / 0.04 * price,
            {"divided by the side": length * height / 0.2 * price})


@question("steps")
def shifts(long=13, short=15, tips=41):
    return (f"Omar works 3 shifts of 6 hours at €{long} an hour and 2 shifts of 4.5 hours at €{short} an hour, and gets €{tips} in "
            f"tips on top. How much does he earn in total, in euros?",
            3 * 6 * long + 2 * 4.5 * short + tips,
            {"forgot the tips": 3 * 6 * long + 2 * 4.5 * short, "one shift of each": 6 * long + 4.5 * short + tips})


@question("steps")
def streaming(month=12.99, year=129.90, years=3):
    return (f"A streaming service costs €{month:.2f} a month, or €{year:.2f} if you pay for a whole year. How much do you save over "
            f"{years} years by paying yearly, in euros?",
            years * (12 * month - year),
            {"gave one year": 12 * month - year})


@question("steps")
def carpool(use=7, distance=420, price=1.90, toll=12.24):
    petrol = distance * use / 100 * price
    return (f"Three friends drive {distance} km. The car uses {use} litres of petrol per 100 km, petrol costs €{price:.2f} a "
            f"litre, and the toll is €{toll:.2f}. They split petrol and toll equally. How much does each pay, in euros?",
            (petrol + toll) / 3,
            {"forgot the toll": petrol / 3, "gave the total": petrol + toll})


@question("steps")
def juice(glasses=40, size=300, water=5):
    litres = glasses * size / 1000
    return (f"Juice is mixed from 1 part concentrate and {water} parts water. How many litres of concentrate are needed for "
            f"{glasses} glasses of {size} ml?",
            litres / (water + 1),
            {"divided by the water": litres / water})


@question("steps")
def sofa(price=960, down=25, months=8, fee=4):
    left = price * (1 - down / 100)
    return (f"Marta buys a sofa for €{price}. She pays {down}% at once and the rest in {months} equal monthly instalments. A fee of "
            f"€{fee} is added to each instalment. How much does she pay each month, in euros?",
            left / months + fee,
            {"forgot the down payment": price / months + fee, "forgot the fee": left / months})


# The sum is easy, but real life adds a catch

@question("catch")
def flour(grams=300, bag=500, people=14):
    bags = grams * people / 4 / bag
    return (f"A recipe for 4 people needs {grams} g of flour. Flour is sold in {bag} g bags. Sam has no flour at home and cooks "
            f"for {people} people. How many bags must Sam buy?",
            ceil(bags),
            {"did not round": bags, "rounded down": int(bags)})


@question("catch")
def fence(length=60, gap=4, price=7.50):
    return (f"A straight fence is {length} m long and has a post every {gap} m, including one at each end. A post costs "
            f"€{price:.2f}. How much do the posts cost in total, in euros?",
            (length / gap + 1) * price,
            {"one post short": length / gap * price})


@question("catch")
def buses(pupils=173, teachers=11, seats=48, price=310):
    needed = (pupils + teachers) / seats
    return (f"A school takes {pupils} pupils and {teachers} teachers on a trip. A bus has {seats} passenger seats and costs "
            f"€{price} to hire. How much do the buses cost in total, in euros?",
            ceil(needed) * price,
            {"rounded down": int(needed) * price, "did not round": needed * price})


@question("catch")
def yoghurt(price=1.20, pots=11):
    return (f"A pot of yoghurt costs €{price:.2f}. The shop has an offer: for every two pots you pay for, you get a third one "
            f"free. What is the lowest price for exactly {pots} pots, in euros?",
            (pots - pots // 3) * price,
            {"ignored the offer": pots * price, "a third off everything": pots * 2 / 3 * price})


@question("catch")
def parking(price=2.50, minutes=200):
    arrives = 9 * 60 + 50
    return (f"A car park charges €{price:.2f} for every hour or part of an hour. A car is parked from {clock(arrives)} to "
            f"{clock(arrives + minutes)}. How much does the driver pay, in euros?",
            ceil(minutes / 60) * price,
            {"did not round": minutes / 60 * price, "rounded down": minutes // 60 * price})


@question("catch")
def plank(length=6, piece=60, cut=2):
    pieces = length * 100 / piece
    return (f"A plank {length} m long is sawn into pieces of {piece} cm. Every cut takes {cut} minutes, and only one cut is made at "
            f"a time. How many minutes does the sawing take?",
            (pieces - 1) * cut,
            {"one cut too many": pieces * cut})


@question("catch")
def stairs(seconds=48, floor=10):
    return (f"Walking up from the 1st to the 4th floor takes {seconds} seconds. How many seconds does it take to walk from the 1st "
            f"to the {floor}th floor at the same pace?",
            seconds / 3 * (floor - 1),
            {"counted floors, not the stairs between them": seconds / 4 * floor})


@question("catch")
def floor(length=4.2, width=3, covers=1.5, price=26):
    boxes = length * width / covers
    return (f"A floor of {length} m by {width} m gets new tiles. They are sold in full boxes only. A box covers {covers} m² and "
            f"costs €{price}. How much do the tiles cost, in euros?",
            ceil(boxes) * price,
            {"did not round": boxes * price, "rounded down": int(boxes) * price})


@question("catch")
def tablets(count=10, hours=8):
    return (f"A patient has {count} tablets and takes one every {hours} hours. How many hours after the first tablet is the last "
            f"one taken?",
            (count - 1) * hours,
            {"one interval too many": count * hours})


@question("catch")
def festival(price=40):
    return (f"A festival runs from 12 July to 3 August, both days included. Cleaning costs €{price} for each day of the festival. "
            f"How much does the cleaning cost in total, in euros?",
            23 * price,
            {"one day short": 22 * price})


@question("catch")
def ferry(cars=50, holds=14, crossing=20):
    trips = ceil(cars / holds)
    return (f"{cars} cars wait on a river bank. The only ferry is on their side, carries {holds} cars at a time and takes "
            f"{crossing} minutes for each crossing. Loading takes no time. How many minutes after the first departure does the last "
            f"car reach the other side?",
            (2 * trips - 1) * crossing,
            {"counted the last way back": 2 * trips * crossing, "forgot the ways back": trips * crossing})


@question("catch")
def cakes(count=7, eggs=4, home=5, price=2.10):
    boxes = (count * eggs - home) / 6
    return (f"A cake needs {eggs} eggs. Lina wants to bake {count} cakes and has {home} eggs at home. Eggs are sold in boxes of 6 "
            f"for €{price:.2f}. How much does she have to spend on eggs, in euros?",
            ceil(boxes) * price,
            {"did not round": boxes * price, "ignored the eggs at home": ceil(count * eggs / 6) * price})


@question("catch")
def watering(every=4):
    return (f"A plant is watered on 1 June and then every {every} days, so the next time is on {1 + every} June. How many times is it "
            f"watered in June, which has 30 days?",
            29 // every + 1,
            {"divided the days": 30 / every, "forgot the first day": 29 // every})


@question("catch")
def shirts(price=28, off=15, shipping=4.90):
    reduced = 2 * price * (1 - off / 100)
    return (f"An online shop charges €{shipping:.2f} for shipping if the price after discounts is below €50, and nothing otherwise. "
            f"Nils orders 2 shirts at €{price} each with a code for {off}% off. How much does he pay in total, in euros?",
            reduced + (shipping if reduced < 50 else 0),
            {"forgot the shipping": reduced, "forgot the discount": 2 * price})


@question("catch")
def torches(count=9, needs=3, pack=8):
    used = count * needs
    return (f"A torch needs {needs} batteries. Batteries are sold in packs of {pack}. Someone buys just enough packs for {count} "
            f"torches and fills them all. How many batteries are left over?",
            ceil(used / pack) * pack - used,
            {"gave the batteries in the last pack that are used": used % pack})


@question("catch")
def bus(every=15, walk=8):
    first, leaves = 6 * 60 + 10, 8 * 60 + 5
    ready = leaves + walk
    return (f"Buses leave every {every} minutes, the first one at {clock(first)}. Ida leaves home at {clock(leaves)} and walks "
            f"{walk} minutes to the stop. At what time does the next bus leave that she can catch?",
            clock(first + ceil((ready - first) / every) * every),
            {"just missed it": clock(first + (ready - first) // every * every), "gave the arrival": clock(ready)})


@question("catch")
def queue(place=100, seats=24, every=5):
    ride = ceil(place / seats)
    return (f"A ride takes {seats} people at a time, and a full one leaves every {every} minutes. The first one leaves now. Zoe is "
            f"number {place} in the queue. In how many minutes does her ride leave?",
            (ride - 1) * every,
            {"one ride too many": ride * every, "did not round": place / seats * every})


@question("catch")
def notebooks(money=20, price=2.80):
    count = int(money / price)
    return (f"A notebook costs €{price:.2f}. Cem has €{money} and buys as many notebooks as possible. How much money is left, in "
            f"euros?",
            money - count * price,
            {"gave the number of notebooks": count})


@question("catch")
def rental(day=9, week=45, days=13):
    return (f"A bike costs €{day} to rent for a day or €{week} for a week of 7 days. What is the lowest price for keeping a bike for "
            f"{days} days, in euros?",
            min(days // 7 * week + days % 7 * day, ceil(days / 7) * week),
            {"one week and single days": days // 7 * week + days % 7 * day, "single days only": days * day})


@question("catch")
def trees(length=200, gap=10):
    return (f"Trees stand on both sides of a straight road {length} m long. On each side there is a tree every {gap} m, including one "
            f"at each end. How many trees are there?",
            2 * (length // gap + 1),
            {"one tree short on each side": 2 * length // gap, "one side only": length // gap + 1})


# Details that don't matter

@question("extra")
def jacket(price=80, off=25, voucher=10, socks=4.50):
    return (f"An €{price} jacket is {off}% off. Ella has a €{voucher} voucher, which is taken off the reduced price of the "
            f"jacket. She also buys 2 pairs of socks at €{socks:.2f} a pair. The shop has 3 floors and opened 12 years ago. "
            f"How much does Ella pay in total, in euros?",
            price * (1 - off / 100) - voucher + 2 * socks,
            {"voucher before the discount": (price - voucher) * (1 - off / 100) + 2 * socks,
             "forgot the socks": price * (1 - off / 100) - voucher})


@question("extra")
def lawn(length=15, width=8, price=14, covers=40):
    boxes = (length * width - 4 * 3) / covers
    return (f"Tom's garden is {length} m by {width} m, and a terrace of 4 m by 3 m inside it gets no grass. Last year he spent "
            f"€240 on the garden. A 2 kg box of grass seed costs €{price} and covers {covers} m². How much does Tom pay for "
            f"enough boxes to seed the rest of the garden once, in euros?",
            ceil(boxes) * price,
            {"did not round": boxes * price})


@question("extra")
def book(pages=384, saturday=60, a_day=34):
    left = pages - 3 * saturday
    return (f"Mina's book has {pages} pages in 24 chapters. She read {saturday} pages on Saturday and twice as many on Sunday. "
            f"Her brother, who is 14, has read 45 pages of his own copy. From Monday, Mina reads {a_day} pages a day. How many "
            f"days does she need to finish the book, counting from Monday?",
            ceil(left / a_day),
            {"subtracted the brother's pages": (left - 45) / a_day})


@question("extra")
def train(price=36):
    return (f"Two adults travel by train with three children, aged 5, 8 and 13. An adult ticket costs €{price}. Children under "
            f"12 pay half price, and everyone else pays the adult price. The journey is 210 km long and takes 1 hour and 45 "
            f"minutes. How much do the tickets cost in total, in euros?",
            3 * price + 2 * price / 2,
            {"half price for all three children": 2 * price + 3 * price / 2})


@question("extra")
def bakery(bread=2.40, roll=0.45, note=20):
    return (f"A bakery opens at 06:30 and has 14 employees. Joel buys 2 loaves of bread at €{bread:.2f} each and 8 rolls at "
            f"€{roll:.2f} each, and pays with a €{note} note. How much change does he get, in euros?",
            note - 2 * bread - 8 * roll,
            {"gave the price": 2 * bread + 8 * roll})


@question("extra")
def laps(count=5, lap=1.2, minutes=36):
    return (f"Hana runs {count} laps around a park in {minutes} minutes and burns 380 kcal. One lap is {lap} km long. Her shoes cost "
            f"€110. What is her average speed, in km/h?",
            count * lap / (minutes / 60),
            {"gave minutes per km": minutes / (count * lap), "one lap": lap / (minutes / 60)})


@question("extra")
def library(fine=0.20, late=9, less=4):
    return (f"A library with 12400 books charges €{fine:.2f} per book for each day it is late. Leo has already paid the yearly fee of "
            f"€15. He returns 3 books {late} days late and 1 book {less} days late. How much is the fine, in euros?",
            (3 * late + less) * fine,
            {"added the yearly fee": (3 * late + less) * fine + 15, "one book each": (late + less) * fine})


@question("extra")
def aquarium(length=80, width=35, height=40, gap=5):
    return (f"An aquarium for 12 fish costs €149. Inside, it is {length} cm long, {width} cm wide and {height} cm high. It is filled "
            f"with water up to {gap} cm below the top edge. How many litres of water are in it?",
            length * width * (height - gap) / 1000,
            {"filled to the top": length * width * height / 1000})


@question("extra")
def hotel(room=95, nights=3, tax=2.50, breakfast=14):
    return (f"A hotel has 120 rooms on 6 floors. Four people stay for {nights} nights in 2 rooms. A room costs €{room} a night, and "
            f"the city tax is €{tax:.2f} per person per night. Breakfast would be €{breakfast} per person, but they don't book it. "
            f"How much do they pay in total, in euros?",
            2 * nights * room + 4 * nights * tax,
            {"paid for breakfast": 2 * nights * room + 4 * nights * (tax + breakfast), "forgot the tax": 2 * nights * room})


@question("extra")
def pizza(count=5):
    return (f"{count} pizzas at €9.50 each, 28 cm wide, are baked for 12 minutes and cut into 8 slices each. Three people eat 4 slices "
            f"each, and four people eat 5 slices each. How many slices are left?",
            count * 8 - 3 * 4 - 4 * 5,
            {"gave the slices eaten": 3 * 4 + 4 * 5})


@question("extra")
def heater(watts=2000, hours=5, days=30, price=0.32):
    power = watts / 1000 * hours * days * price
    return (f"A heater weighs 4 kg, was bought for €79 last winter and uses {watts} watts. It runs {hours} hours a day for {days} days. "
            f"Electricity costs €{price:.2f} per kWh. How much does the electricity for these {days} days cost, in euros?",
            power,
            {"added the price of the heater": power + 79})


@question("extra")
def music(pupils=28):
    players = pupils * 4 / 7
    return (f"A class has {pupils} pupils, 15 of them girls, and a teacher who is 41. Four sevenths of the pupils play an instrument. A "
            f"quarter of those who play one play the piano. How many pupils play an instrument, but not the piano?",
            players * 3 / 4,
            {"gave the piano players": players / 4, "forgot the piano": players})


@question("extra")
def flight(boarding=45, passport=35):
    leaves, lands = 10 * 60 + 25, 13 * 60 + 10
    return (f"A plane with 186 passengers takes off at {clock(leaves)} and lands at {clock(lands)}, in the same time zone. A ticket "
            f"costs €140. Boarding starts {boarding} minutes before take-off, and passport control takes until {passport} minutes "
            f"after landing. How many minutes are there between the start of boarding and the end of passport control?",
            boarding + lands - leaves + passport,
            {"gave the flight time": lands - leaves})


@question("extra")
def orchard(crates=18, holds=24, bad=5, price=2.50):
    return (f"An orchard planted in 1998 has 340 trees. This week it fills {crates} crates with {holds} kg of apples each. {bad}% of "
            f"these apples are spoilt and thrown away, and the rest is sold for €{price:.2f} per kg. How much does the orchard take "
            f"in, in euros?",
            crates * holds * (1 - bad / 100) * price,
            {"sold the spoilt ones": crates * holds * price})


@question("extra")
def swimming(lengths=60, pool=25, minutes=40):
    return (f"The water in a {pool} m pool is 27 °C, and entry costs €5. Kai swims {lengths} lengths of the pool in {minutes} minutes. "
            f"How many metres does Kai swim per minute on average?",
            lengths * pool / minutes,
            {"there and back as one length": 2 * lengths * pool / minutes})


@question("extra")
def photos(size=128, apps=41, videos=35, photo=4):
    return (f"A phone was bought for €599 two years ago and has {size} GB of storage. The system and apps take up {apps} GB, and videos "
            f"take up {videos} GB. The rest is free. A photo takes {photo} MB, and 1 GB is 1000 MB. How many photos fit into the free "
            f"storage?",
            (size - apps - videos) * 1000 / photo,
            {"forgot the videos": (size - apps) * 1000 / photo, "forgot what is used": size * 1000 / photo})


@question("extra")
def concert(rows=40, seats=25, sold=85, price=32):
    return (f"A band with 5 members plays for 2 hours in a hall with {rows} rows of {seats} seats. {sold}% of the seats are sold, at "
            f"€{price} each. How much money do the tickets bring in, in euros?",
            rows * seats * sold / 100 * price,
            {"sold every seat": rows * seats * price})


@question("extra")
def jam(fruit=4.20, sugar=1.60, jars=12):
    cost = 3 * fruit + 1.5 * sugar
    return (f"A 60-year-old recipe for jam takes 3 kg of strawberries and 1.5 kg of sugar, cooks for 25 minutes and fills {jars} jars. "
            f"Strawberries cost €{fruit:.2f} per kg and sugar costs €{sugar:.2f} per kg. How much do the ingredients for one jar cost, "
            f"in euros?",
            cost / jars,
            {"gave the total": cost})


@question("extra")
def van(day=65, per_km=0.30, days=2, km=240):
    return (f"A van with 3 seats holds 12 m³. It costs €{day} a day to rent, plus €{per_km:.2f} per km. Someone who got their driving "
            f"licence in 2015 rents it for {days} days and drives {km} km in total. How much does that cost, in euros?",
            days * day + km * per_km,
            {"paid for one day": day + km * per_km, "forgot the distance": days * day})


@question("extra")
def charity(runners=36, km=8, gives=1.25, shirt=6):
    return (f"A charity run starts at 10:00. Each of the {runners} runners runs {km} km and gets a T-shirt, which the city pays for at "
            f"€{shirt} each. A sponsor gives the charity €{gives:.2f} for every km that a runner runs. How much does the sponsor give in "
            f"total, in euros?",
            runners * km * gives,
            {"took off the T-shirts": runners * km * gives - runners * shirt})


# Something is missing. Each has a twin that can be answered

@question("answerable")
def parents(distance=120, speed=80, stop=20):
    return (f"Mia's parents live {distance} km away. She drives there at an average of {speed} km/h while moving, and stops "
            f"once for {stop} minutes. How many minutes does the trip take in total?",
            distance / speed * 60 + stop,
            {"forgot the stop": distance / speed * 60})


@question("missing")
def parents_gap(speed=80, stop=20):
    return (f"Mia drives to her parents. She drives at an average of {speed} km/h while moving, and stops once for {stop} "
            f"minutes. How many minutes does the trip take in total?",
            CANNOT, {})


@question("answerable")
def gym(fee=45, a_month=29, months=8):
    return (f"A gym charges a joining fee of €{fee}, paid once, and €{a_month} a month. Ben joins and stays for {months} "
            f"months. How much does he pay in total, in euros?",
            fee + a_month * months,
            {"forgot the fee": a_month * months})


@question("missing")
def gym_gap(a_month=29, months=8):
    return (f"A gym charges a joining fee, paid once, and €{a_month} a month. Ben joins and stays for {months} months. How "
            f"much does he pay in total, in euros?",
            CANNOT,
            {"ignored the fee": a_month * months})


@question("answerable")
def museum(adult=14, child=6, people=12, children=4):
    return (f"A group of {people} people visits a museum. {children} of them are children, and the others are adults. An adult ticket "
            f"costs €{adult} and a child ticket €{child}. How much do the tickets cost in total, in euros?",
            (people - children) * adult + children * child,
            {"everyone an adult": people * adult})


@question("missing")
def museum_gap(adult=14, child=6, people=12):
    return (f"A group of {people} people visits a museum. Some of them are children, and the others are adults. An adult ticket costs "
            f"€{adult} and a child ticket €{child}. How much do the tickets cost in total, in euros?",
            CANNOT,
            {"everyone an adult": people * adult, "half and half": people / 2 * (adult + child)})


@question("answerable")
def wage(old=16, new=17.20):
    return (f"Nadia's hourly wage goes up from €{old:.2f} to €{new:.2f}. By how many percent does it go up?",
            (new - old) / old * 100,
            {"divided by the new wage": (new - old) / new * 100, "gave the difference": new - old})


@question("missing")
def wage_gap(rise=1.20):
    return (f"Nadia's hourly wage goes up by €{rise:.2f}. By how many percent does it go up?",
            CANNOT,
            {"took euros for percent": rise, "took cents for percent": rise * 100})


@question("answerable")
def oil(size=3000, full=40, a_day=25):
    return (f"An oil tank holds {size} litres and is {full}% full. The heating uses {a_day} litres a day. In how many days is the tank "
            f"empty?",
            size * full / 100 / a_day,
            {"started with a full tank": size / a_day})


@question("missing")
def oil_gap(full=40, a_day=25):
    return (f"An oil tank is {full}% full. The heating uses {a_day} litres a day. In how many days is the tank empty?",
            CANNOT,
            {"took percent for litres": full / a_day})


@question("answerable")
def boots(price=120, off=30, voucher=9):
    return (f"A pair of boots costs €{price}. The price is reduced by {off}%, and Kim uses a €{voucher} voucher on the reduced price. How "
            f"much does Kim pay, in euros?",
            price * (1 - off / 100) - voucher,
            {"voucher before the discount": (price - voucher) * (1 - off / 100), "forgot the voucher": price * (1 - off / 100)})


@question("missing")
def boots_gap(off=30, voucher=9):
    return (f"The price of a pair of boots is reduced by {off}%, and Kim uses a €{voucher} voucher on the reduced price. How much does "
            f"Kim pay, in euros?",
            CANNOT,
            {"started at 100": 100 - off - voucher})


@question("answerable")
def novel(pages=320, read=120, speed=25):
    return (f"Theo has read {read} pages of a book with {pages} pages, and reads {speed} pages an hour. How many more hours does Theo "
            f"need to finish it?",
            (pages - read) / speed,
            {"started from the beginning": pages / speed})


@question("missing")
def novel_gap(read=120, speed=25):
    return (f"Theo has read {read} pages of a book, and reads {speed} pages an hour. How many more hours does Theo need to finish it?",
            CANNOT,
            {"gave the hours so far": read / speed})


@question("answerable")
def express(distance=300, minutes=225):
    leaves = 8 * 60 + 35
    return (f"A train leaves at {clock(leaves)}, arrives at {clock(leaves + minutes)} and covers {distance} km. What is its average "
            f"speed, in km/h?",
            distance / (minutes / 60),
            {"took the minutes as decimals": distance / 3.45})


@question("missing")
def express_gap(distance=300):
    return (f"A train leaves at 08:35 and covers {distance} km. What is its average speed, in km/h?",
            CANNOT, {})


@question("answerable")
def plot(length=14, around=46):
    return (f"A rectangular garden is {length} m long, and its perimeter is {around} m. What is its area, in m²?",
            length * (around / 2 - length),
            {"took one length off the perimeter": length * (around - length)})


@question("missing")
def plot_gap(around=46):
    return (f"A rectangular garden has a perimeter of {around} m. What is its area, in m²?",
            CANNOT,
            {"made it a square": (around / 4) ** 2})


@question("answerable")
def ages(older=4, together=30):
    return (f"Tom is {older} years older than Ida. Together they are {together} years old. How old is Tom?",
            (together + older) / 2,
            {"gave Ida's age": (together - older) / 2, "split it equally": together / 2 + older})


@question("missing")
def ages_gap(older=4):
    return (f"Tom is {older} years older than Ida. How old is Tom?",
            CANNOT, {"gave the difference": older})


@question("answerable")
def coffee(cups=140, price=3.20, cost=0.70):
    return (f"A café sells {cups} cups of coffee a day at €{price:.2f} each. The ingredients for a cup cost €{cost:.2f}. How much is left "
            f"per day after paying for the ingredients, in euros?",
            cups * (price - cost),
            {"forgot the ingredients": cups * price})


@question("missing")
def coffee_gap(cups=140, price=3.20):
    return (f"A café sells {cups} cups of coffee a day at €{price:.2f} each and has to pay for the ingredients. How much is left per day "
            f"after paying for the ingredients, in euros?",
            CANNOT,
            {"forgot the ingredients": cups * price})


@question("answerable")
def pens(box=9, holds=20, single=0.60):
    return (f"A box of {holds} pens costs €{box}. A single pen costs €{single:.2f}. How much cheaper is one pen from the box than a single "
            f"pen, in euros?",
            single - box / holds,
            {"gave the price per pen": box / holds})


@question("missing")
def pens_gap(box=9, single=0.60):
    return (f"A box of pens costs €{box}. A single pen costs €{single:.2f}. How much cheaper is one pen from the box than a single pen, in "
            f"euros?",
            CANNOT, {})
