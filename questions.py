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
    return f"{int(minutes) // 60:02}:{int(minutes) % 60:02}"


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
