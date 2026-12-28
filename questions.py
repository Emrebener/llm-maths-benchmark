"""Pilot questions. Each answer is computed from the numbers in the question; `hand` is a second,
separately worked answer that must match. None means the question cannot be answered."""
from fractions import Fraction as F
from math import ceil

E = lambda s: F(s)  # exact decimals

QUESTIONS = [
 # id, kind, text, computed, hand, known wrong answers
 ("bill", "steps", "Five friends have a restaurant bill of €142.50 and add a 12% tip. Omar only had a drink, so he pays €9.60, and the other four split the rest equally. How much does each of the four pay, in euros?",
  (E("142.50")*E("1.12")-E("9.60"))/4, "37.50", {"forgot the tip": (E("142.50")-E("9.60"))/4, "split by five": (E("142.50")*E("1.12")-E("9.60"))/5}),
 ("phone", "steps", "A phone plan costs €18 a month for the first 6 months and €27 a month after that, plus a one-off connection fee of €30. What is the average cost per month over a 24-month contract, in euros?",
  F(6*18+18*27+30, 24), "26", {"forgot the fee": F(6*18+18*27, 24), "averaged the two prices": F(18+27, 2)}),
 ("bath", "steps", "A 90-litre bathtub fills at 12 litres a minute, but the plug lets out 3 litres a minute. After 4 minutes, Nora fixes the plug. How many minutes does it take to fill the tub, counted from the start?",
  4+F(90-4*(12-3), 12), "8.5", {"leak never fixed": F(90, 9), "ignored the leak": F(90, 12), "left out the first 4 minutes": F(54, 12)}),
 ("drive", "steps", "Jonas leaves at 09:40. He drives 150 km at an average of 100 km/h, takes a 25-minute break, then drives another 120 km at an average of 80 km/h. At what time does he arrive (24-hour clock, HH:MM)?",
  9*60+40+F(150, 100)*60+25+F(120, 80)*60, "785", {"forgot the break": 9*60+40+180}),
 ("paint", "steps", "A room is 5 m long, 4 m wide and 2.5 m high. The door and window take up 5 m² of the walls. Ida paints the walls, but not the ceiling, with two coats. One litre of paint covers 10 m². How many litres does she need?",
  F((2*(5+4)*E("2.5")-5)*2, 10), "8", {"one coat": F(4), "forgot door and window": F(9), "painted the ceiling": F(12)}),
 ("savings", "steps", "Priya earns €2,400 a month. She spends 35% of it on rent and a quarter of what is left on food. She saves half of what then remains. How many euros does she save in a year?",
  2400*E("0.65")*F(3, 4)/2*12, "7020", {"gave one month": F(585), "food as a quarter of the salary": 2400*(1-E("0.35")-E("0.25"))/2*12}),
 ("coat", "steps", "A shop raises the price of a €120 coat by 25%, and later takes 30% off the new price. Kim buys two of these coats at the final price and pays with three €100 notes. How much change does Kim get, in euros?",
  300-2*120*E("1.25")*E("0.7"), "90", {"added the percentages": 300-2*120*E("0.95")}),
 ("commute", "steps", "Alex's car uses 6.5 litres of petrol per 100 km, and petrol costs €1.80 a litre. Alex drives 22 km to work and 22 km back, 5 days a week. How much does the petrol for 10 weeks cost, in euros?",
  F(22*2*5*10)*E("6.5")/100*E("1.80"), "257.40", {"one way only": F(22*5*10)*E("6.5")/100*E("1.80")}),
 ("flour", "catch", "A recipe for 4 people needs 300 g of flour. Flour is sold in 500 g bags. Sam has no flour at home and cooks for 14 people. How many bags must Sam buy?",
  F(ceil(F(300*14, 4*500))), "3", {"did not round": F(300*14, 4*500), "rounded down": F(2)}),
 ("fence", "catch", "A straight fence is 60 m long and has a post every 4 m, including one at each end. A post costs €7.50. How much do the posts cost in total, in euros?",
  (F(60, 4)+1)*E("7.50"), "120", {"one post short": F(60, 4)*E("7.50")}),
 ("buses", "catch", "A school takes 173 pupils and 11 teachers on a trip. A bus has 48 passenger seats and costs €310 to hire. How much do the buses cost in total, in euros?",
  F(ceil(F(173+11, 48))*310), "1240", {"rounded down": F(3*310), "forgot whole buses": F(184, 48)*310}),
 ("yoghurt", "catch", "A pot of yoghurt costs €1.20. The shop has an offer: for every two pots you pay for, you get a third one free. What is the lowest price for exactly 11 pots, in euros?",
  (11-11//3)*E("1.20"), "9.60", {"ignored the offer": 11*E("1.20"), "a third off everything": 11*F(2, 3)*E("1.20")}),
 ("jacket", "extra", "An €80 jacket is 25% off. Ella has a €10 voucher, which is taken off the reduced price of the jacket. She also buys 2 pairs of socks at €4.50 a pair. The shop has 3 floors and opened 12 years ago. How much does Ella pay in total, in euros?",
  80*E("0.75")-10+2*E("4.50"), "59", {"voucher before the discount": (80-10)*E("0.75")+9, "forgot the socks": F(50)}),
 ("lawn", "extra", "Tom's garden is 15 m by 8 m, and a terrace of 4 m by 3 m inside it gets no grass. Last year he spent €240 on the garden. A 2 kg box of grass seed costs €14 and covers 40 m². How much does Tom pay for enough boxes to seed the rest of the garden once, in euros?",
  F(ceil(F(15*8-4*3, 40))*14), "42", {"did not round to whole boxes": F(108, 40)*14}),
 ("book", "extra", "Mina's book has 384 pages in 24 chapters. She read 60 pages on Saturday and twice as many on Sunday. Her brother, who is 14, has read 45 pages of his own copy. From Monday, Mina reads 34 pages a day. How many days does she need to finish the book, counting from Monday?",
  F(384-60-120, 34), "6", {"subtracted the brother's pages": F(384-180-45, 34)}),
 ("train", "extra", "Two adults travel by train with three children, aged 5, 8 and 13. An adult ticket costs €36. Children under 12 pay half price, and everyone else pays the adult price. The journey is 210 km long and takes 1 hour and 45 minutes. How much do the tickets cost in total, in euros?",
  F(3*36+2*18), "144", {"half price for all three children": F(2*36+3*18)}),
 ("parents", "answerable", "Mia's parents live 120 km away. She drives there at an average of 80 km/h while moving, and stops once for 20 minutes. How many minutes does the trip take in total?",
  F(120, 80)*60+20, "110", {"forgot the stop": F(90)}),
 ("parents-gap", "missing", "Mia drives to her parents. She drives at an average of 80 km/h while moving, and stops once for 20 minutes. How many minutes does the trip take in total?",
  None, None, {}),
 ("gym", "answerable", "A gym charges a joining fee of €45, paid once, and €29 a month. Ben joins and stays for 8 months. How much does he pay in total, in euros?",
  F(45+8*29), "277", {"forgot the fee": F(8*29)}),
 ("gym-gap", "missing", "A gym charges a joining fee, paid once, and €29 a month. Ben joins and stays for 8 months. How much does he pay in total, in euros?",
  None, None, {"ignored the fee": F(8*29)}),
]

if __name__ == "__main__":
    from collections import Counter
    assert len({q[0] for q in QUESTIONS}) == len(QUESTIONS)
    for id, kind, text, ans, hand, wrong in QUESTIONS:
        assert (ans is None) == (hand is None), id
        if ans is not None: assert ans == F(hand), (id, ans, hand)
        for why, w in wrong.items(): assert w != ans, (id, why)
        print(f"{id:12} {kind:11} {'cannot be determined' if ans is None else float(ans)}", {k: round(float(v), 3) for k, v in wrong.items()})
    print(len(QUESTIONS), Counter(q[1] for q in QUESTIONS))
