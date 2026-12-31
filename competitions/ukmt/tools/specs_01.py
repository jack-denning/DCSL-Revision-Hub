from itertools import permutations
from math import sqrt
from common import challenge, mcq, num, one, parts, section

BOOKLETS = [{
 "id": "1", "file": "booklets/01-smart-arithmetic.js", "pdf": "", "name": "Smart arithmetic", "keys": ["x2", "sqrt", "frac", "br"],
 "sections": [
  section("order", "Order and signs", "Order of operations and signs",
    "Work from the inside brackets outwards. "
    "Taking away a negative is the same as adding: $5-(-3)=8$. "
    "Do $\\times$ and $\\div$ before $+$ and $-$. "
    "Dividing by a fraction is the same as multiplying by it upside down: $5\\div\\tfrac15=5\\times5$.",
    ("Work out $8-(3-(5-9))$.", [("5-9=-4", "inside brackets first"), ("3-(-4)=7", "next brackets"), ("8-7=1", "")]),
    parts("Work out", "Start with the innermost brackets and write down each step.",
          num("a", "$6-(2-7)$", 11, "11", 6 - (2 - 7)), num("b", "$-3-(-4-5)$", 6, "6", -3 - (-4 - 5)), num("c", "$10-(4-(6-9))$", 3, "3", 10 - (4 - (6 - 9))), num("d", "$4-3\\times(1-5)$", 16, "16", 4 - 3 * (1 - 5))),
    parts("Work out", "Moving the brackets changes the answer, so do exactly what they say.",
          num("a", "$24\\div(6\\div2)$", 8, "8", 24 / (6 / 2)), num("b", "$(24\\div6)\\div2$", 2, "2", 24 / 6 / 2), num("c", "$3\\div((6\\div2)\\div4)$", 4, "4", 3 / (6 / 2 / 4)), num("d", "$7\\div(1\\div7)$", 49, "49", 7 / (1 / 7))),
    parts("One pair of brackets is put into $\\;12-4\\times2+1$.", "Try the brackets round $12-4$, round $2+1$ and round $4\\times2+1$.",
          num("a", "What is the largest answer you can make?", 17, "(12-4)\\times2+1=17", max(12 - 8 + 1, (12 - 4) * 2 + 1, 12 - (4 * 2 + 1), 12 - 4 * (2 + 1))),
          num("b", "What is the smallest answer you can make?", 0, "12-4\\times(2+1)=0", min(12 - 8 + 1, (12 - 4) * 2 + 1, 12 - (4 * 2 + 1), 12 - 4 * (2 + 1))))),
  section("shortcuts", "Avoid long sums", "Avoid the long calculation",
    "If a calculation looks horrible, there is nearly always a shortcut. "
    "Look for a number that appears twice, and take it out as a factor. "
    "Use a nearby easy number: $998=1000-2$. "
    "Pair numbers up in a long sum. "
    "Cancel before you multiply.",
    ("Work out $37\\times64+63\\times64$.", [("(37+63)\\times64", "64 appears twice"), ("100\\times64=6400", "")]),
    parts("Work out", "Which number appears twice? Which round number is close?",
          num("a", "$48\\times37+52\\times37$", 3700, "3700", 48 * 37 + 52 * 37), num("b", "$998\\times7$", 6986, "6986", 998 * 7), num("c", "$99\\times99+99$", 9900, "99\\times100=9900", 99 * 99 + 99),
          num("d", "$25\\times36$", 900, "100\\times9=900", 25 * 36), num("e", "$3.7\\times45+6.3\\times45$", 450, "450", 3.7 * 45 + 6.3 * 45)),
    parts("Use $a^2-b^2=(a+b)(a-b)$ to work out", "Add the two numbers, subtract them, then multiply.",
          num("a", "$101^2-99^2$", 400, "200\\times2=400", 101 ** 2 - 99 ** 2), num("b", "$57^2-43^2$", 1400, "100\\times14=1400", 57 ** 2 - 43 ** 2), num("c", "$2026^2-2025^2$", 4051, "4051\\times1=4051", 2026 ** 2 - 2025 ** 2)),
    parts("Work out", "Pair the numbers up. How many pairs are there, and what is each pair worth?",
          num("a", "$1-2+3-4+\\dots+99-100$", -50, "50\\times(-1)=-50", sum(n if n % 2 else -n for n in range(1, 101))), num("b", "$1+2+3+\\dots+40$", 820, "20\\times41=820", sum(range(41))), num("c", "$5+10+15+\\dots+100$", 1050, "10\\times105=1050", sum(range(5, 101, 5)))),
    parts("Work out", "Cancel first. Don't multiply anything out.",
          num("a", "$\\dfrac{36\\times55\\times14}{18\\times11\\times7}$", 20, "2\\times5\\times2=20", 36 * 55 * 14 / (18 * 11 * 7)), num("b", "$\\dfrac{444\\times444}{444+444+444+444}$", 111, "\\tfrac{444}{4}=111", 444 ** 2 / 1776)),
    laws=["ab+ac=a(b+c)", "a^2-b^2=(a+b)(a-b)"]),
  section("size", "Big numbers and units", "Big numbers, decimals and units",
    "Write large numbers with their zeros and cancel zeros in pairs. "
    "To divide by a decimal, multiply both numbers by 10 or 100 first. "
    "Change everything into the same units before you start. "
    "0.1 of an hour is 6 minutes, not 10 minutes.",
    ("A factory uses 4 million litres of water to fill 8 thousand tanks. How much goes in each tank?", [("\\dfrac{4\\,000\\,000}{8000}=\\dfrac{4000}{8}", "cancel three zeros from each"), ("=500\\text{ litres}", "")]),
    parts("Work out", "Count the zeros. For division by a decimal, multiply both numbers by the same power of 10.",
          num("a", "6 million ÷ 30 thousand", 200, "200", 6e6 / 3e4), num("b", "0.4 million × 50, written in full", 20000000, "20\\,000\\,000", 4e5 * 50), num("c", "$0.06\\times0.5$", "0.03", "0.03", 6 * 5 / 1000), num("d", "$3.6\\div0.09$", 40, "\\tfrac{360}{9}=40", 360 / 9)),
    parts("", "There are 60 minutes in an hour, so use fractions of 60.",
          num("a", "How many minutes are there in 0.35 hours?", 21, "21", .35 * 60), num("b", "Write 18 minutes in hours, as a decimal.", "0.3", "0.3", 18 / 60),
          num("c", "How many complete days are there in one million seconds?", 11, "11", 10 ** 6 // 86400, hint="A day has 24 × 60 × 60 seconds. Round to get close, then check.")),
    one("A tap drips 20 times a minute. It takes 4000 drips to fill 1 litre. How many litres does it waste in a day?", "7.2", "7.2\\text{ litres}", "Find the drips in a day: $20\\times60\\times24$. Can you cancel before multiplying?", 20 * 60 * 24 / 4000),
    one("A sheet of paper is 0.1 mm thick. It is folded in half 10 times. How thick is it now, in cm?", "10.24", "0.1\\times2^{10}=102.4\\text{ mm}=10.24\\text{ cm}", "Each fold doubles the thickness. $2^{10}=1024$.", .01 * 2 ** 10)),
  section("digits", "Last digits and size", "Use last digits and rough size",
    "In a multiple choice paper, you can often find the right option without the full calculation. "
    "The last digit of a sum or product depends only on the last digits you started with. "
    "Round the numbers to see roughly how big the answer is. "
    "One known fact gives you many others.",
    ("One of 5061, 5561, 5566 and 6561 is equal to $67\\times83$. Which is it?", [("7\\times3=21", "so the last digit is 1: not 5566"), ("70\\times80=5600", "so it is close to 5600"), ("5561", "")]),
    parts("Find the last digit of", "Only the last digits matter.",
          num("a", "$37\\times48$", 6, "6", 37 * 48 % 10), num("b", "$123\\times457+89$", 0, "0", (123 * 457 + 89) % 10), num("c", "$19^2+28^2$", 5, "5", (19 ** 2 + 28 ** 2) % 10)),
    parts("You are told that $34\\times27=918$. Use this to work out", "Compare each calculation with $34\\times27$. What has changed?",
          num("a", "$3.4\\times0.27$", "0.918", "0.918", 34 * 27 / 1000), num("b", "$918\\div2.7$", 340, "340", 9180 / 27), num("c", "$35\\times27$", 945, "918+27=945", 35 * 27), num("d", "$68\\times13.5$", 918, "918", 68 * 13.5, hint="One number has doubled and the other has halved.")),
    one("The digits 1, 2, 3 and 4 are each used once to make two two-digit numbers. The two numbers are multiplied. What is the largest possible answer?", 1312, "41\\times32=1312",
        "The two largest digits should be the tens. Then try both ways of placing 1 and 2.", max((10 * a + b) * (10 * c + d) for a, b, c, d in permutations([1, 2, 3, 4])))),
  challenge("Smart arithmetic questions nearly always come in Questions 1–15, so aim to be quick and accurate.",
    mcq("1–15", "What is the value of $\\;5-6+7-8+9-10+11$?", ["5", "6", "7", "8", "11"], "D", "\\text{D}\\quad 8", "Pair the numbers up after the 5: $-6+7$, and so on.", 5 - 6 + 7 - 8 + 9 - 10 + 11, 8),
    mcq("1–15", "What is the value of $\\;(75\\times44+25\\times44)\\div11$?", ["40", "300", "400", "440", "4400"], "C", "\\text{C}\\quad 400", "Which number appears twice?", (75 * 44 + 25 * 44) / 11, 400),
    mcq("1–15", "A machine counts 5 coins every second. Roughly how long does it take to count one million coins?", ["2 hours", "2 days", "2 weeks", "2 months", "2 years"], "B", "\\text{B}\\quad 2\\text{ days}", "How many seconds does it take? A day has about 86 000 seconds.", 1e6 / 5 / 86400, 200000 / 86400),
    mcq("1–15", "What is the value of $\\;2026\\times2024-2025^2$?", ["−1", "0", "1", "2025", "4050"], "A", "\\text{A}\\quad -1", "Write 2026 as $2025+1$ and 2024 as $2025-1$.", 2026 * 2024 - 2025 ** 2, -1),
    mcq("16–20", "What is the value of $\\;\\sqrt{101^2-20^2}$?", ["81", "90", "98", "99", "100"], "D", "\\text{D}\\quad 99", "Use the difference of two squares. Are the two factors square numbers?", sqrt(101 ** 2 - 400), 99),
    mcq("16–20", "The number $10^{20}-20$ is written out in full. What is the sum of its digits?", ["161", "162", "168", "170", "180"], "D", "\\text{D}\\quad 170", "Try $10^3-20$ and $10^4-20$ first. What is the pattern?", sum(map(int, str(10 ** 20 - 20))), 170)),
 ]}]
