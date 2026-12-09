r"""0580 Extended booklets 5-7 (Number), from the department's revision PDFs."""
from math import sqrt, log, ceil
from common import (sf, choice, hm, clock, ratio, money, surd, SURDS, RAT, SURD_MSG, RAT_MSG)

PC = "Type the percentage without the % sign."

BOOKLETS = [
# ================================================================ 5
{
 "id": "5", "file": "booklets/05-ratio-rates-time-and-money.js", "pdf": "pdfs/0580-05-ratio-rates-time-and-money.pdf", "name": "Ratio, rates, time and money",
 "keys": ["x2", "pow", "sqrt", "frac", "br"],
 "sections": [
  {"id": "ratio", "tab": "Ratio", "title": "Ratio",
   "note": {"text": "To divide in the ratio $a:b$, find one share $=\\dfrac{\\text{total}}{a+b}$, then multiply. Make the units the same before simplifying. "
                    "To compare value for money, find the cost of the same amount of each (e.g. per 100 g)."},
   "examples": [{"q": "Divide \\$180 in the ratio $2:7$.",
     "rows": [["2+7=9\\text{ parts}", ""], ["\\text{one part}=180\\div9=\\$20", ""], ["2\\times20=\\$40,\\quad 7\\times20=\\$140", "check: $40+140=180$"]]}],
   "qs": [
    {"stem": "Write each ratio in its simplest form.", "calc": False, "hint": "Divide every part by the HCF. Change to the same units first; for fractions, multiply every part by the common denominator.",
     "parts": [
      {"l": "a", "q": "$24:36$", **ratio(2, 3)},
      {"l": "b", "q": "1.5 kg : 600 g", **ratio(5, 2), "hint": "1.5 kg = 1500 g, so the ratio is 1500 : 600."},
      {"l": "c", "q": "$\\tfrac23:\\tfrac34$", **ratio(8, 9), "hint": "Multiply both by 12: $8:9$."},
      {"l": "d", "q": "$45:60:75$", **ratio(3, 4, 5)}]},
    {"stem": None, "calc": False, "hint": "Add the parts of the ratio, divide the total by that, then multiply by each part.",
     "parts": [
      {"l": "a", "q": "Divide \\$240 in the ratio $5:3$.", "t": "list", "noX": True, "a": ["150", "90"], "show": "\\$150,\\ \\$90", "web": "Type both amounts, separated by a comma."},
      {"l": "b", "q": "Divide 84 kg in the ratio $2:3:7$.", "t": "list", "noX": True, "a": ["14", "21", "49"], "show": "14\\text{ kg},\\ 21\\text{ kg},\\ 49\\text{ kg}", "web": "Type the three amounts, separated by commas."}]},
    {"stem": "The ratio of boys to girls in a club is $4:5$. There are 35 girls.", "calc": False, "hint": "5 parts are 35 girls, so one part is 7.",
     "parts": [{"l": "", "q": "How many boys are there, and how many members altogether?", "t": "fill", "pieces": [{"tex": "\\text{boys}="}, {"s": 0}, {"tex": "\\qquad\\text{members}="}, {"s": 1}],
                "slots": [{"a": "28"}, {"a": "63"}], "show": "28\\text{ boys};\\ 63\\text{ members}"}]},
    {"stem": "A recipe for 6 people uses 450 g of flour, 300 ml of milk and 3 eggs.", "calc": False, "hint": "Find the amounts for 1 person (divide by 6), then multiply by 10.",
     "parts": [{"l": "", "q": "Find the amounts needed for 10 people.", "t": "fill", "pieces": [{"tex": "\\text{flour}"}, {"s": 0}, {"tex": "\\text{ g}\\quad\\text{milk}"}, {"s": 1}, {"tex": "\\text{ ml}\\quad\\text{eggs}"}, {"s": 2}],
                "slots": [{"a": "750"}, {"a": "500"}, {"a": "5"}], "show": "750\\text{ g flour, }500\\text{ ml milk, }5\\text{ eggs}"}]},
    {"stem": "A map has a scale of $1:50\\,000$.", "calc": False, "hint": "1 cm on the map is 50 000 cm = 500 m = 0.5 km in real life.",
     "parts": [
      {"l": "a", "q": "Find the real distance represented by 6.4 cm, in km.", "t": "num", "a": "3.2", "show": "3.2\\text{ km}", "chk": 6.4 * 50000 / 100000},
      {"l": "b", "q": "Find the map distance for 4.5 km, in cm.", "t": "num", "a": "9", "show": "9\\text{ cm}", "chk": 4.5 * 100000 / 50000}]},
    {"stem": "Rice is sold in a 500 g bag for \\$3.40 or a 750 g bag for \\$4.95.", "calc": False, "hint": "Find the cost of 100 g in each bag: divide the price by 5 and by 7.5.",
     "parts": [{"l": "", "q": "Which bag is better value? Show your working.", **choice(["500 g bag", "750 g bag", "Same value"], 1, "750\\text{ g bag (\\$0.66 per 100 g against \\$0.68)}")}]}]},
  {"id": "rates", "tab": "Rates", "title": "Rates",
   "note": {"text": "Learn: $\\text{speed}=\\dfrac{\\text{distance}}{\\text{time}}$. Formulas such as $\\text{density}=\\dfrac{\\text{mass}}{\\text{volume}}$ and $\\text{pressure}=\\dfrac{\\text{force}}{\\text{area}}$ are given in the question. "
                    "Change minutes to hours before using a speed in km/h: 45 minutes is 0.75 hours. To change km/h to m/s, multiply by 1000 and divide by 3600."},
   "examples": [{"q": "A car travels 150 km in 2 hours 30 minutes. Find its average speed.",
     "rows": [["2\\text{ h }30\\text{ min}=2.5\\text{ h}", "30 minutes is 0.5 hours"], ["\\text{speed}=\\dfrac{150}{2.5}=60\\text{ km/h}", ""]]}],
   "qs": [
    {"stem": None, "calc": True, "hint": "Multiply or divide by the rate. For exchange rates: pounds → dollars multiply by 1.27; dollars → pounds divide by 1.27.",
     "parts": [
      {"l": "a", "q": "Ana is paid \\$14.50 per hour. Find her pay for 37.5 hours.", **money("543.75"), "chk": 14.5 * 37.5},
      {"l": "b", "q": "The exchange rate is £1 = \\$1.27. Change £350 to dollars, and change \\$200 to pounds.", "t": "fill", "pieces": [{"tex": "\\$"}, {"s": 0}, {"tex": "\\qquad£"}, {"s": 1}],
       "slots": [{"a": "444.50"}, {"a": "157.48"}], "show": "\\$444.50;\\ £157.48", "chk": [350 * 1.27, 157.48]},
      {"l": "c", "q": "Water flows into a tank at 12 litres per minute. How long does it take to fill 450 litres?", "t": "fill", "pieces": [{"s": 0}, {"tex": "\\text{ min }"}, {"s": 1}, {"tex": "\\text{ s}"}],
       "slots": [{"a": "37"}, {"a": "30"}], "show": "37.5\\text{ min}=37\\text{ min }30\\text{ s}"},
      {"l": "d", "q": "A car uses 6.8 litres of fuel per 100 km. How much fuel does it use for 350 km?", "t": "num", "a": "23.8", "show": "23.8\\text{ litres}", "chk": 6.8 * 3.5}]},
    {"stem": None, "calc": True, "hint": "Change the time to hours first: 45 minutes = 0.75 h, 24 minutes = 0.4 h.",
     "parts": [
      {"l": "a", "q": "A cyclist travels 45 km in 3 hours 45 minutes. Find the average speed, in km/h.", "t": "num", "a": "12", "show": "12\\text{ km/h}", "chk": 45 / 3.75},
      {"l": "b", "q": "A train travels at 120 km/h for 2 hours 24 minutes. Find the distance, in km.", "t": "num", "a": "288", "show": "288\\text{ km}", "chk": 120 * 2.4},
      {"l": "c", "q": "Change 54 km/h into m/s.", "t": "num", "a": "15", "show": "15\\text{ m/s}", "chk": 54 * 1000 / 3600}]},
    {"stem": None, "calc": True, "hint": "Density = mass ÷ volume. Population density = people ÷ area. Pressure = force ÷ area.",
     "parts": [
      {"l": "a", "q": "A block has mass 540 g and volume 200 cm³. Find its density in g/cm³.", "t": "num", "a": "2.7", "show": "2.7\\text{ g/cm}^3", "chk": 540 / 200},
      {"l": "b", "q": "A city of 2.4 million people covers 605 km². Find its population density, in people per km².", "t": "num", "a": "3970", "show": "3970\\text{ people/km}^2", "chk": 2.4e6 / 605, "tol": 5},
      {"l": "c", "q": "A force of 600 N acts on an area of 0.15 m². Find the pressure in N/m².", "t": "num", "a": "4000", "show": "4000\\text{ N/m}^2", "chk": 600 / 0.15}]}]},
  {"id": "time", "tab": "Time", "title": "Time",
   "note": {"text": "3.15 p.m. is 15 15 on the 24-hour clock. When crossing time zones, find the arrival time in the starting zone first, then adjust for the time difference."},
   "examples": [{"q": "A bus leaves at 22 40 and the journey takes 3 hours 35 minutes. When does it arrive?",
     "rows": [["22\\,40+3\\text{ h}=01\\,40", "past midnight, so the next day"], ["01\\,40+35\\text{ min}=02\\,15", "arrives at 02 15 the next day"]]}],
   "qs": [
    {"stem": None, "calc": False, "hint": "Add the hours, then the minutes; going past 24 00 means the next day. For (b), find the London time on arrival, then add 9 hours.",
     "parts": [
      {"l": "a", "q": "A flight departs at 21 45 and lasts 7 hours 50 minutes. Find the arrival time.", **clock(5, 35), "show": "05\\,35\\text{ the next day}"},
      {"l": "b", "q": "Seoul is 9 hours ahead of London. A flight leaves London at 19 30 local time and takes 11 hours 15 minutes. Find the local time in Seoul when it arrives.", **clock(15, 45), "show": "15\\,45\\text{ the next day}"}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam-style questions",
   "note": {"text": "Exam-style questions, with marks in brackets. Show your working in the real exam: here you only enter final answers."},
   "examples": [],
   "qs": [
    {"stem": "Ali, Ben and Cara share \\$720 in the ratio $2:3:4$.", "calc": False, "hint": "One part is $720\\div9=\\$80$. For (b), Ben gives $\\tfrac14$ of \\$240 to Ali.",
     "parts": [
      {"l": "a", "q": "Find Cara’s share.", "t": "num", "a": "320", "show": "\\$320", "marks": 2},
      {"l": "b", "q": "Ben then gives $\\tfrac14$ of his share to Ali. Find the new ratio Ali : Ben : Cara in its simplest form.", **ratio(11, 9, 16), "show": "220:180:320=11:9:16", "marks": 3}]},
    {"stem": "A train leaves at 09 47 and arrives at 13 08. It travels 268 km.", "calc": True, "hint": "From 09 47 to 13 08 is 3 hours 21 minutes = 3.35 hours. For (c), time = distance ÷ speed.",
     "parts": [
      {"l": "a", "q": "Find the journey time.", **hm(3, 21), "marks": 1},
      {"l": "b", "q": "Find the average speed, in km/h.", "t": "num", "a": "80", "show": "80\\text{ km/h}", "marks": 2, "chk": 268 / (3 + 21 / 60)},
      {"l": "c", "q": "A second train leaves at 10 15 and travels the same route at an average speed of 107.2 km/h. Find its arrival time.", **clock(12, 45), "show": "2.5\\text{ h, so }12\\,45", "marks": 2}]},
    {"stem": "Gold has a density of 19.3 g/cm³. A gold bar is a cuboid measuring 15 cm by 5 cm by 4 cm.", "calc": True, "hint": "Volume $=15\\times5\\times4$ cm³. Mass = density × volume.",
     "parts": [
      {"l": "a", "q": "Find the mass of the bar in kilograms.", "t": "num", "a": "5.79", "show": "5.79\\text{ kg}", "marks": 2, "chk": 19.3 * 300 / 1000},
      {"l": "b", "q": "Gold costs \\$68.40 per gram. Find the value of the bar, giving your answer in standard form.", **sf("3.96", "5"), "show": "\\$3.96\\times10^5", "marks": 2}]},
    {"stem": "€1 = \\$1.08 and £1 = €1.17.", "calc": True, "hint": "Pounds → euros: × 1.17. Euros → dollars: × 1.08.",
     "parts": [
      {"l": "a", "q": "Change £500 into dollars.", **money("631.80"), "marks": 2, "chk": 500 * 1.17 * 1.08},
      {"l": "b", "q": "A camera costs £420 in London and \\$560 in New York. Where is it cheaper?", **choice(["London", "New York"], 0, "\\text{London (\\$530.71)}"), "marks": 3},
      {"l": "b", "q": "By how many dollars is it cheaper?", **money("29.29"), "chk": 560 - 420 * 1.17 * 1.08, "tol": 0.005}]}]}]},
# ================================================================ 6
{
 "id": "6", "file": "booklets/06-percentages-and-exponential-growth.js", "pdf": "pdfs/0580-06-percentages-and-exponential-growth.pdf", "name": "Percentages and exponential growth",
 "keys": ["x2", "pow", "sqrt", "frac", "br", "ge"],
 "sections": [
  {"id": "change", "tab": "Percentage change", "title": "Percentages and percentage change",
   "note": {"text": "Use multipliers: increase by 14% means $\\times1.14$; decrease by 7.5% means $\\times0.925$. "
                    "$\\text{Percentage change}=\\dfrac{\\text{change}}{\\text{original}}\\times100$. Profit or loss is a percentage of the cost price."},
   "examples": [{"q": "A price falls from \\$64 to \\$56. Find the percentage decrease.",
     "rows": [["\\text{change}=64-56=8", ""], ["\\dfrac{8}{64}\\times100=12.5\\%", "divide by the original value"]]}],
   "qs": [
    {"stem": None, "calc": False, "hint": "10% is one tenth, 5% is half of 10%, and 150% is one and a half times. For (d), divide 18 by 72.",
     "parts": [
      {"l": "a", "q": "Find 35% of 80.", "t": "num", "a": "28", "show": "28"},
      {"l": "b", "q": "Find 12.5% of 640.", "t": "num", "a": "80", "show": "80"},
      {"l": "c", "q": "Find 150% of 46.", "t": "num", "a": "69", "show": "69"},
      {"l": "d", "q": "Write 18 as a percentage of 72.", "t": "num", "a": "25", "show": "25\\%", "web": PC}]},
    {"stem": None, "calc": True, "hint": "Increase by 14%: × 1.14. Decrease by 7.5%: × 0.925. Percentage change = change ÷ original × 100.",
     "parts": [
      {"l": "a", "q": "Increase \\$250 by 14%.", "t": "num", "a": "285", "show": "\\$285", "chk": 250 * 1.14},
      {"l": "b", "q": "Decrease 68 kg by 7.5%.", "t": "num", "a": "62.9", "show": "62.9\\text{ kg}", "chk": 68 * 0.925},
      {"l": "c", "q": "A price rises from \\$40 to \\$46. Find the percentage increase.", "t": "num", "a": "15", "show": "15\\%", "web": PC, "chk": 6 / 40 * 100},
      {"l": "d", "q": "A value falls from 2500 to 2150. Find the percentage decrease.", "t": "num", "a": "14", "show": "14\\%", "web": PC, "chk": 350 / 2500 * 100}]},
    {"stem": None, "calc": True, "hint": "Profit (or loss) ÷ cost price × 100.", "web": PC,
     "parts": [
      {"l": "a", "q": "A bike is bought for \\$120 and sold for \\$150. Find the percentage profit.", "t": "num", "a": "25", "show": "25\\%", "chk": 30 / 120 * 100},
      {"l": "b", "q": "A phone is bought for \\$80 and sold for \\$68. Find the percentage loss.", "t": "num", "a": "15", "show": "15\\%", "chk": 12 / 80 * 100}]}]},
  {"id": "reverse", "tab": "Reverse percentages", "title": "Reverse percentages",
   "note": {"text": "Original value = new value ÷ multiplier. Never take the percentage of the new value."},
   "examples": [{"q": "After a 25% increase, a price is \\$60. Find the original price.",
     "rows": [["\\text{original}\\times1.25=60", "an increase of 25% is ×1.25"], ["\\text{original}=60\\div1.25=\\$48", "not $60-25\\%$ of 60"]]}],
   "qs": [
    {"stem": "Find the original value.", "calc": True, "hint": "Work out the multiplier (e.g. a 15% discount is × 0.85), then divide the new value by it.",
     "parts": [
      {"l": "a", "q": "After a 20% increase, a price is \\$90.", "t": "num", "a": "75", "show": "\\$75", "chk": 90 / 1.2, "wrong": [{"v": "72", "msg": "That is 20% off \\$90. Divide by the multiplier 1.2 instead."}]},
      {"l": "b", "q": "After a 15% discount, a price is \\$68.", "t": "num", "a": "80", "show": "\\$80", "chk": 68 / 0.85},
      {"l": "c", "q": "After a 3.5% pay rise, a salary is \\$31 050.", "t": "num", "a": "30000", "show": "\\$30\\,000", "chk": 31050 / 1.035},
      {"l": "d", "q": "An item is sold for \\$253 at a profit of 15%. Find the cost price.", "t": "num", "a": "220", "show": "\\$220", "chk": 253 / 1.15}]}]},
  {"id": "interest", "tab": "Interest", "title": "Interest",
   "note": {"text": "Simple interest $=\\dfrac{PRT}{100}$. Compound interest: total $=P\\left(1+\\dfrac{r}{100}\\right)^n$. These formulas are not given in the exam. "
                    "Interest earned = total − amount invested."},
   "examples": [{"q": "\\$1500 is invested at 2% per year compound interest. Find the total after 4 years.",
     "rows": [["1500\\times1.02^4", "multiplier 1.02, four times"], ["=\\$1623.65", "to the nearest cent"]]}],
   "qs": [
    {"stem": None, "calc": True, "hint": "Simple: $\\tfrac{2000\\times3\\times5}{100}$. Compound: $5000\\times1.04^3$; the interest is the total minus 5000.",
     "parts": [
      {"l": "a", "q": "Find the simple interest on \\$2000 at 3% per year for 5 years.", "t": "num", "a": "300", "show": "\\$300", "chk": 2000 * 3 * 5 / 100},
      {"l": "b", "q": "\\$5000 is invested at 4% per year compound interest. Find the total after 3 years and the interest earned.", "t": "fill",
       "pieces": [{"tex": "\\text{total }\\$"}, {"s": 0, "wide": True}, {"tex": "\\qquad\\text{interest }\\$"}, {"s": 1, "wide": True}],
       "slots": [{"a": "5624.32"}, {"a": "624.32"}], "show": "\\$5624.32;\\ \\$624.32", "chk": [5000 * 1.04 ** 3, 5000 * 1.04 ** 3 - 5000], "tol": 0.005}]},
    {"stem": None, "calc": True, "hint": "The interest is \\$144 over 4 years, so \\$36 per year. What percentage of \\$800 is \\$36?",
     "parts": [{"l": "", "q": "\\$800 is invested at $r$% per year simple interest. After 4 years the total is \\$944. Find $r$.", "t": "num", "a": "4.5", "show": "r=4.5", "chk": 144 / 4 / 800 * 100}]},
    {"stem": None, "calc": True, "hint": "Try values of $n$ in $3000\\times1.025^n$ until it first goes over 3500.",
     "parts": [{"l": "", "q": "\\$3000 is invested at 2.5% per year compound interest. After how many complete years will the total first exceed \\$3500?", "t": "num", "a": "7", "show": "7\\text{ years}",
                "chk": ceil(log(3500 / 3000) / log(1.025))}]}]},
  {"id": "growth", "tab": "Growth and decay", "title": "Exponential growth and decay",
   "note": {"text": "Value after $n$ years = starting value × (multiplier)$^n$. Growth by 3% is a multiplier of 1.03; decay by 12% is a multiplier of 0.88."},
   "examples": [{"q": "A colony of 400 insects grows by 15% each week. Find the number after 6 weeks.",
     "rows": [["400\\times1.15^6", ""], ["=925.2\\dots\\approx925\\text{ insects}", "round to a whole number"]]}],
   "qs": [
    {"stem": None, "calc": True, "hint": "Multiplier 0.88, four times: $18\\,000\\times0.88^4$.",
     "parts": [{"l": "", "q": "A car is worth \\$18 000. Its value falls by 12% each year. Find its value after 4 years.", **money("10794.52"), "chk": 18000 * 0.88 ** 4, "tol": 0.005}]},
    {"stem": "A town has a population of 25 000, which grows by 3% each year.", "calc": True, "hint": "Population after $n$ years $=25\\,000\\times1.03^n$. For (b), try values of $n$.",
     "parts": [
      {"l": "a", "q": "Find the population after 10 years.", "t": "num", "a": "33598", "show": "33\\,598", "chk": 25000 * 1.03 ** 10, "tol": 0.5, "web": "Give a whole number."},
      {"l": "b", "q": "After how many complete years will the population first exceed 40 000?", "t": "num", "a": "16", "show": "16\\text{ years}", "chk": ceil(log(40000 / 25000) / log(1.03))}]},
    {"stem": None, "calc": True, "hint": "A 20% fall each hour is a multiplier of 0.8: $80\\times0.8^5$.",
     "parts": [{"l": "", "q": "An 80 g sample of a substance decays so that its mass falls by 20% each hour. Find its mass after 5 hours.", "t": "num", "a": "26.2", "show": "26.2\\text{ g}", "chk": 80 * 0.8 ** 5, "tol": 0.05}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam-style questions",
   "note": {"text": "Exam-style questions, with marks in brackets. Show your working in the real exam: here you only enter final answers."},
   "examples": [],
   "qs": [
    {"stem": "A shop reduces all prices by 30% in a sale.", "calc": True, "hint": "(a) Sale price = original × 0.7. (b) Original price = cost × 1.4. (c) Compare the sale price with the cost price.",
     "parts": [
      {"l": "a", "q": "A coat costs \\$84 in the sale. Find its original price.", "t": "num", "a": "120", "show": "\\$120", "marks": 2, "chk": 84 / 0.7},
      {"l": "b", "q": "The original price gave the shop a profit of 40% on the cost price. Find the cost price.", **money("85.71"), "marks": 2, "chk": 120 / 1.4, "tol": 0.005},
      {"l": "c", "q": "Is there a profit or a loss when the coat is sold in the sale?", **choice(["Profit", "Loss"], 1, "\\text{loss}"), "marks": 2},
      {"l": "c", "q": "Find the percentage profit or loss.", "t": "num", "a": "2", "show": "2\\%\\text{ loss}", "web": PC, "chk": (120 / 1.4 - 84) / (120 / 1.4) * 100, "tol": 0.005}]},
    {"stem": "Sami invests \\$6000 at 3.2% per year compound interest. Tia invests \\$6000 at 3.6% per year simple interest.", "calc": True,
     "hint": "Sami: $6000\\times1.032^8$. Tia: $6000+\\tfrac{6000\\times3.6\\times8}{100}$.",
     "parts": [{"l": "", "q": "Find how much each of them has after 8 years.", "t": "fill", "pieces": [{"tex": "\\text{Sami }\\$"}, {"s": 0, "wide": True}, {"tex": "\\quad\\text{Tia }\\$"}, {"s": 1, "wide": True}],
                "slots": [{"a": "7719.49"}, {"a": "7728"}], "show": "\\text{Sami \\$7719.49, Tia \\$7728}", "marks": 5, "chk": [6000 * 1.032 ** 8, 6000 + 6000 * 3.6 * 8 / 100], "tol": 0.005},
               {"l": "", "q": "Who has more money?", **choice(["Sami", "Tia"], 1, "\\text{Tia}")},
               {"l": "", "q": "By how much?", **money("8.51"), "chk": 6000 + 6000 * 3.6 * 8 / 100 - 6000 * 1.032 ** 8, "tol": 0.005, "ph": "Difference in dollars"}]},
    {"stem": None, "calc": True, "hint": "Three years of decay: $\\left(1-\\tfrac{x}{100}\\right)^3=0.7$. Take the cube root of 0.7.",
     "parts": [{"l": "", "q": "The value of a machine falls by $x$% each year. After 3 years it is worth 70% of its original value. Find $x$.", "t": "num", "a": "11.2", "show": "\\left(1-\\tfrac{x}{100}\\right)^3=0.7;\\ x=11.2", "marks": 3,
                "chk": (1 - 0.7 ** (1 / 3)) * 100, "tol": 0.05}]},
    {"stem": "The number of bacteria in a dish doubles every 3 hours. At the start there are 500 bacteria.", "calc": False, "hint": "12 hours is 4 lots of 3 hours, so the number doubles 4 times. After $t$ hours it has doubled $\\tfrac t3$ times.",
     "parts": [
      {"l": "a", "q": "Find the number of bacteria after 12 hours.", "t": "num", "a": "8000", "show": "8000", "marks": 2, "chk": 500 * 2 ** 4},
      {"l": "b", "q": "Write down a formula for the number of bacteria, $N$, after $t$ hours.", "t": "expr", "a": "500*2^(t/3)", "vars": ["t"], "show": "N=500\\times2^{\\frac t3}", "marks": 1, "dom": [0, 6], "web": "Type it like 500×2^(t/3)."}]}]}]},
# ================================================================ 7
{
 "id": "7", "file": "booklets/07-surds.js", "pdf": "pdfs/0580-07-surds.pdf", "name": "Surds",
 "keys": ["x2", "pow", "sqrt", "frac", "br", "pm"],
 "sections": [
  {"id": "simplify", "tab": "Simplifying", "title": "Simplifying surds",
   "note": {"text": "The rules for surds:", "laws": ["\\sqrt{ab}=\\sqrt a\\sqrt b", "\\sqrt{\\dfrac ab}=\\dfrac{\\sqrt a}{\\sqrt b}"],
            "after": "Look for the largest square factor: $\\sqrt{72}=\\sqrt{36}\\sqrt2=6\\sqrt2$. You can only add or subtract surds with the same number under the root."},
   "examples": [{"q": "Simplify $\\sqrt{50}+\\sqrt{8}$.",
     "rows": [["\\sqrt{50}=\\sqrt{25}\\sqrt2=5\\sqrt2", "largest square factor of 50 is 25"], ["\\sqrt8=\\sqrt4\\sqrt2=2\\sqrt2", ""], ["5\\sqrt2+2\\sqrt2=7\\sqrt2", "now they are like terms"]]}],
   "qs": [
    {"stem": "Simplify", "calc": False, "web": "Type √ as sqrt, e.g. 2sqrt5 or 2√5.", "hint": "Split each number into (square number) × (other factor), e.g. $20=4\\times5$, then take the square root of the square.",
     "parts": [
      {"l": "a", "q": "$\\sqrt{20}$", "t": "num", "a": "2sqrt(5)", "exact": True, "show": "2\\sqrt5", "form": surd(2, 5)},
      {"l": "b", "q": "$\\sqrt{72}$", "t": "num", "a": "6sqrt(2)", "exact": True, "show": "6\\sqrt2", "form": surd(6, 2)},
      {"l": "c", "q": "$\\sqrt{200}-\\sqrt{32}$", "t": "num", "a": "6sqrt(2)", "exact": True, "show": "6\\sqrt2", "form": surd(6, 2), "hint": "$\\sqrt{200}=10\\sqrt2$ and $\\sqrt{32}=4\\sqrt2$."},
      {"l": "d", "q": "$\\sqrt{48}+\\sqrt{27}$", "t": "num", "a": "7sqrt(3)", "exact": True, "show": "7\\sqrt3", "form": surd(7, 3)},
      {"l": "e", "q": "$\\sqrt5\\times\\sqrt{15}$", "t": "num", "a": "5sqrt(3)", "exact": True, "show": "5\\sqrt3", "form": surd(5, 3), "hint": "$\\sqrt5\\times\\sqrt{15}=\\sqrt{75}=\\sqrt{25}\\sqrt3$."},
      {"l": "f", "q": "$\\dfrac{\\sqrt{45}}{\\sqrt5}$", "t": "num", "a": "3", "show": "3"}]},
    {"stem": None, "calc": False, "hint": "$\\sqrt{50}=5\\sqrt2$ and $\\sqrt{18}=3\\sqrt2$.",
     "parts": [{"l": "", "q": "Write $\\sqrt{50}+\\sqrt{18}$ in the form $k\\sqrt2$.", "t": "num", "a": "8sqrt(2)", "exact": True, "show": "8\\sqrt2", "form": surd(8, 2)}]}]},
  {"id": "expand", "tab": "Expanding brackets", "title": "Expanding brackets",
   "note": {"text": "Expand as with algebra, using $\\sqrt a\\times\\sqrt a=a$. $(a+\\sqrt b)(a-\\sqrt b)=a^2-b$: the surds cancel."},
   "examples": [{"q": "Expand and simplify $(1+\\sqrt3)^2$.",
     "rows": [["(1+\\sqrt3)(1+\\sqrt3)=1+\\sqrt3+\\sqrt3+3", "four terms"], ["=4+2\\sqrt3", "collect the whole numbers and the surds"]]}],
   "qs": [
    {"stem": "Expand and simplify", "calc": False, "web": "Type it like 4sqrt3 + 3.", "hint": "Multiply every term in the first bracket by every term in the second. $\\sqrt5\\times\\sqrt5=5$.",
     "parts": [
      {"l": "a", "q": "$\\sqrt3\\left(4+\\sqrt3\\right)$", "t": "num", "a": "4sqrt(3)+3", "exact": True, "show": "4\\sqrt3+3", "form": {"re": SURDS, "msg": SURD_MSG}},
      {"l": "b", "q": "$\\left(2+\\sqrt5\\right)\\left(3-\\sqrt5\\right)$", "t": "num", "a": "1+sqrt(5)", "exact": True, "show": "1+\\sqrt5", "form": {"re": SURDS, "msg": SURD_MSG}},
      {"l": "c", "q": "$\\left(\\sqrt7-2\\right)^2$", "t": "num", "a": "11-4sqrt(7)", "exact": True, "show": "11-4\\sqrt7", "form": {"re": SURDS, "msg": SURD_MSG}},
      {"l": "d", "q": "$\\left(3+\\sqrt2\\right)\\left(3-\\sqrt2\\right)$", "t": "num", "a": "7", "show": "7"}]},
    {"stem": "A rectangle has sides $\\left(3+\\sqrt2\\right)$ cm and $\\left(3-\\sqrt2\\right)$ cm.", "calc": False, "hint": "Area: multiply the sides. Perimeter: add all four sides; the surds cancel.",
     "parts": [{"l": "", "q": "Find its area and its perimeter.", "t": "fill", "pieces": [{"tex": "\\text{area}="}, {"s": 0}, {"tex": "\\text{ cm}^2\\qquad\\text{perimeter}="}, {"s": 1}, {"tex": "\\text{ cm}"}],
                "slots": [{"a": "7"}, {"a": "12"}], "show": "\\text{area }7\\text{ cm}^2;\\ \\text{perimeter }12\\text{ cm}"}]}]},
  {"id": "rationalise", "tab": "Rationalising", "title": "Rationalising the denominator",
   "note": {"text": "For $\\dfrac{a}{\\sqrt b}$: multiply top and bottom by $\\sqrt b$. For $\\dfrac{a}{b+\\sqrt c}$: multiply top and bottom by $b-\\sqrt c$."},
   "examples": [{"q": "Rationalise the denominator of $\\dfrac{6}{3-\\sqrt3}$.",
     "rows": [["\\dfrac{6(3+\\sqrt3)}{(3-\\sqrt3)(3+\\sqrt3)}", "multiply top and bottom by $3+\\sqrt3$"], ["=\\dfrac{6(3+\\sqrt3)}{9-3}=\\dfrac{6(3+\\sqrt3)}{6}", "the surds cancel in the bottom"], ["=3+\\sqrt3", ""]]}],
   "qs": [
    {"stem": "Rationalise the denominator and simplify.", "calc": False, "web": "Type it like (sqrt5+1)/2.", "hint": "For $\\sqrt b$ on the bottom, multiply top and bottom by $\\sqrt b$. For $b\\pm\\sqrt c$, multiply by the same bracket with the opposite sign.",
     "parts": [
      {"l": "a", "q": "$\\dfrac{10}{\\sqrt5}$", "t": "num", "a": "2sqrt(5)", "exact": True, "show": "2\\sqrt5", "form": {"re": RAT, "msg": RAT_MSG}},
      {"l": "b", "q": "$\\dfrac{6}{\\sqrt3}$", "t": "num", "a": "2sqrt(3)", "exact": True, "show": "2\\sqrt3", "form": {"re": RAT, "msg": RAT_MSG}},
      {"l": "c", "q": "$\\dfrac{2}{\\sqrt5-1}$", "t": "num", "a": "(sqrt(5)+1)/2", "exact": True, "show": "\\dfrac{\\sqrt5+1}{2}", "form": {"re": RAT, "msg": RAT_MSG}},
      {"l": "d", "q": "$\\dfrac{4}{3+\\sqrt5}$", "t": "num", "a": "3-sqrt(5)", "exact": True, "show": "3-\\sqrt5", "form": {"re": RAT, "msg": RAT_MSG}},
      {"l": "e", "q": "$\\dfrac{\\sqrt2+1}{\\sqrt2-1}$", "t": "num", "a": "3+2sqrt(2)", "exact": True, "show": "3+2\\sqrt2", "form": {"re": RAT, "msg": RAT_MSG}, "hint": "Multiply top and bottom by $\\sqrt2+1$. The bottom becomes $2-1=1$."}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam-style questions",
   "note": {"text": "Exam-style questions, with marks in brackets. Show your working in the real exam: here you only enter final answers."},
   "examples": [],
   "qs": [
    {"stem": None, "calc": False, "hint": "(a) $\\sqrt{75}=5\\sqrt3$, $\\sqrt{12}=2\\sqrt3$. (b) Multiply top and bottom by $3+\\sqrt2$; the bottom becomes $9-2=7$.",
     "parts": [
      {"l": "a", "q": "Simplify $\\sqrt{75}-\\sqrt{12}$.", "t": "num", "a": "3sqrt(3)", "exact": True, "show": "3\\sqrt3", "form": surd(3, 3), "marks": 2},
      {"l": "b", "q": "Write $\\dfrac{14}{3-\\sqrt2}$ in the form $a+b\\sqrt2$.", "t": "num", "a": "6+2sqrt(2)", "exact": True, "show": "6+2\\sqrt2", "form": {"re": RAT, "msg": RAT_MSG}, "marks": 3}]},
    {"stem": "A right-angled triangle has shorter sides of length $\\left(2+\\sqrt3\\right)$ cm and $\\left(2-\\sqrt3\\right)$ cm.", "calc": False,
     "hint": "(a) Pythagoras: square each side and add; the $4\\sqrt3$ terms cancel. (b) Area $=\\tfrac12\\times$ base × height.",
     "parts": [
      {"l": "a", "q": "Find the exact length of the hypotenuse.", "t": "num", "a": "sqrt(14)", "exact": True, "show": "\\sqrt{14}\\text{ cm}", "marks": 3},
      {"l": "b", "q": "Find the area of the triangle.", "t": "num", "a": "1/2", "show": "\\tfrac12\\text{ cm}^2", "marks": 2}]},
    {"stem": None, "calc": False, "hint": "Collect the $x$ terms: $2=5x-\\sqrt3x=x(5-\\sqrt3)$. Then divide and rationalise.",
     "parts": [{"l": "", "q": "Solve $\\sqrt3x+2=5x$, giving your answer in the form $\\dfrac{a+\\sqrt b}{c}$.", "t": "num", "a": "(5+sqrt(3))/11", "exact": True, "form": {"re": RAT, "msg": RAT_MSG},
                "show": "x=\\dfrac{2}{5-\\sqrt3}=\\dfrac{5+\\sqrt3}{11}", "marks": 3}]},
    {"stem": None, "calc": False, "hint": "$(2+\\sqrt k)^2=4+4\\sqrt k+k$. Compare with $11+4\\sqrt7$.",
     "parts": [{"l": "", "q": "Given that $\\left(2+\\sqrt k\\right)^2=11+4\\sqrt7$, find the value of $k$.", "t": "num", "a": "7", "show": "k=7", "marks": 2}]}]}]},
]
