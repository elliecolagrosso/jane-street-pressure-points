from collections import Counter

# Ellie Colagrosso's solution to the Jane Street November 2026 Puzzle: Pressure Points
# Solves the 19 letter-bag groups and extracts the
# gained and lost letters to determine the final answer.


#General Setup/ Settings

bags = """
Ø AAAABBIRRST AAACDEGHHHILMPRS AABCIILPTY AABDEHNNOORRSTTUY AABDORRST
AADEILPSS AADERRSUVY AADIMNTU AADMNNOT AAEEEHLNOOPRRSSTTTT AAGJRTU AAKNSS
ABBDEELOSSSU ABEEGLNSTW ABIIILNSTTY ABOW ACCGRUX ACDENO ACEILP
ACFINRRRSTTUU ACRX AEEFGIKNPRRR AEEHNV AEGHRT AEGILNRST AEHHLT AEIINST
AEILLNPSU AEQRSU AGIJLOOT AHTU AIIIIJJLNSSTTUV AIIM AIINSSSTTUX AIMMOS AIX
AMNY AORTY AST BEQSSTUU CCDNOOTU CCILR CDENOOS CEIMNOWX CEINOPRSSUX CEMRRUY
CIIMTV CORSS DIRT DNOW EEFIR EEHLTVW EEHRT EEIMSS EFL EHMO EHNORT EINN ENRT
ESTW FIRST GHIRT GIMNNOWY GO HOSTU HPU IILNOSV IPTTU IX MOO NSU OPRT SW T V
""".split()
bags = ["" if bag == "Ø" else bag for bag in bags]
def check_match(word, bag):
    """
    Compares a word with a letter bag to determine whether
    the bag has one extra letter (+), one missing letter (-),
    contains an exact match (=), or does not match.
    """
    word_letters = Counter(word)
    bag_letters = Counter(bag)
    extra = bag_letters - word_letters
    missing = word_letters - bag_letters
    if sum(extra.values()) == 1 and sum(missing.values()) == 0:
        return "+", list(extra.keys())[0]
    elif sum(missing.values()) == 1 and sum(extra.values()) == 0:
        return "-", list(missing.keys())[0]
    elif sum(extra.values()) == 0 and sum(missing.values()) == 0:
        return "=", ""
    else:
        return None

# Tracks the letter bags that have not yet been assigned to a group.
unused_bags = bags.copy()


def check_group(words, bags):
    """
    Checks four word-and-bag pairs to verify that the group
    contains exactly one extra letter, one missing letter,
    and two exact matches.
    """
    results = []
    for i in range(len(words)):
        result = check_match(words[i], bags[i])
        results.append(result)

    plus_count = 0
    minus_count = 0
    exact_count = 0

    for result in results:
        if result[0] == "+":
            plus_count += 1
        elif result[0] == "-":
            minus_count += 1
        elif result[0] == "=":
            exact_count += 1

    
    if plus_count == 1 and minus_count == 1 and exact_count == 2:
        print("Valid group!")
        return True
    else:
        print("Invalid group!")
        return False



def find_matches(word, bags):
    """
    Searches through the available letter bags and returns
    all bags that match the given word.
    """
    matches = []

    for bag in bags:
        result = check_match(word, bag)
        if result is not None:
            matches.append(bag)

    return matches

def find_group(words, bags):
    """
    Finds a valid combination of four unique letter bags
    that matches the four words in a group.
    """
    candidates = []

    for word in words:
        matches = find_matches(word, bags)
        candidates.append(matches)

    for bag1 in candidates[0]:
        for bag2 in candidates[1]:
            for bag3 in candidates[2]:
                for bag4 in candidates[3]:

                    possible_bags = [bag1, bag2, bag3, bag4]

                    if len(set(possible_bags)) == 4:
                        if check_group(words, possible_bags):
                            print("FOUND IT!")
                            return possible_bags


# Queen Emoji Words and Bags

queen_words = ["MAY", "MERCURY", "DEACON", "TAYLOR"]

queen_bags = find_group(queen_words, unused_bags)
print("Queen:", queen_bags)

for bag in queen_bags:
    unused_bags.remove(bag)


# Compass Emoji Words and Bags

compass_words = ["NORTH", "EAST", "SOUTH", "WEST"]

compass_bags = find_group(compass_words, unused_bags)
print("Compass:", compass_bags)

for bag in compass_bags:
    unused_bags.remove(bag)

#Pigpen Emoji Words and Bags

pigpen_words = ["S", "U", "V", "T"] 

pigpen_bags = find_group(pigpen_words, unused_bags)
print("Pigpen:", pigpen_bags)

for bag in pigpen_bags:
    unused_bags.remove(bag)

# Barça Emoji Words and Bags

barca_words = ["MESSI", "XAVI", "BUSQUETS", "INIESTA"]

barca_bags = find_group(barca_words, unused_bags)
print("Barça:", barca_bags)

for bag in barca_bags:
    unused_bags.remove(bag)

# PlayStation Emoji Words and Bags

playstation_words = ["TRIANGLE", "CIRCLE", "CROSS", "SQUARE"]

playstation_bags = find_group(playstation_words, unused_bags)
print("PlayStation:", playstation_bags)

for bag in playstation_bags:
    unused_bags.remove(bag)

# Sistine Madonna Emoji Words and Bags

madonna_words = ["MADONNA", "SAINTBARBARA", "PUTTI", "SAINTSIXTUS"]

madonna_bags = find_group(madonna_words, unused_bags)
print("Sistine Madonna:", madonna_bags)

for bag in madonna_bags:
    unused_bags.remove(bag)

# Monopoly Emoji Words and Bags

monopoly_words = ["FREEPARKING", "GOTOJAIL", "GO", "JAILJUSTVISITING"]

monopoly_bags = find_group(monopoly_words, unused_bags)
print("Monopoly:", monopoly_bags)

for bag in monopoly_bags:
    unused_bags.remove(bag)

# Baseball Diamond Emoji Words and Bags

baseball_words = ["SECOND", "FIRST", "HOME", "THIRD"]

baseball_bags = find_group(baseball_words, unused_bags)
print("Baseball:", baseball_bags)

for bag in baseball_bags:
    unused_bags.remove(bag)

# Diamond Model Emoji Words and Bags

diamond_words = ["ADVERSARY", "CAPABILITY", "VICTIM", "INFRASTRUCTURE"]

diamond_bags = find_group(diamond_words, unused_bags)
print("Diamond Model:", diamond_bags)

for bag in diamond_bags:
    unused_bags.remove(bag)

# Beijing Altars Emoji Words and Bags

altars_words = ["EARTH", "SUN", "HEAVEN", "MOON"]

altars_bags = find_group(altars_words, unused_bags)
print("Beijing Altars:", altars_bags)

for bag in altars_bags:
    unused_bags.remove(bag)

# Joystick Emoji Words and Bags

joystick_words = ["UP", "RIGHT", "DOWN", "LEFT"]

joystick_bags = find_group(joystick_words, unused_bags)
print("Joystick:", joystick_bags)

for bag in joystick_bags:
    unused_bags.remove(bag)

# Washington DC Emoji Words and Bags

dc_words = ["NORTHPORTALESTATES", "NORTHEASTBOUNDARY", "BLUEPLAINS", "PALISADES"]

dc_bags = find_group(dc_words, unused_bags)
print("Washington DC:", dc_bags)

for bag in dc_bags:
    unused_bags.remove(bag)

# Orchestra Emoji Words and Bags

orchestra_words = ["PERCUSSION", "DOUBLEBASSES", "CONDUCTOR", "VIOLINS"]

orchestra_bags = find_group(orchestra_words, unused_bags)
print("Orchestra:", orchestra_bags)

for bag in orchestra_bags:
    unused_bags.remove(bag)

# Southern Cross Emoji Words and Bags

cross_words = ["GACRUX", "IMAI", "ACRUX", "MIMOSA"]

cross_bags = find_group(cross_words, unused_bags)
print("Southern Cross:", cross_bags)

for bag in cross_bags:
    unused_bags.remove(bag)

# Clock Emoji Words and Bags

clock_words = ["TWELVE", "THREE", "SIX", "NINE"]

clock_bags = find_group(clock_words, unused_bags)
print("Clock:", clock_bags)

for bag in clock_bags:
    unused_bags.remove(bag)

# Ship Emoji Words and Bags

ship_words = ["BOW", "STARBOARD", "STERN", "PORT"]

ship_bags = find_group(ship_words, unused_bags)
print("Ship:", ship_bags)

for bag in ship_bags:
    unused_bags.remove(bag)

# Colorado Neighbours Emoji Words and Bags

colorado_words = ["WYOMING", "KANSAS", "NEWMEXICO", "UTAH"]

colorado_bags = find_group(colorado_words, unused_bags)
print("Colorado:", colorado_bags)

for bag in colorado_bags:
    unused_bags.remove(bag)

# India Emoji Words and Bags

india_words = ["HIMACHALPRADESH", "WESTBENGAL", "TAMILNADU", "GUJARAT"]

india_bags = find_group(india_words, unused_bags)
print("India:", india_bags)

for bag in india_bags:
    unused_bags.remove(bag)

# NFPA 704 Emoji Words and Bags

nfpa_words = ["FIRE", "INSTABILITY", "SPECIAL", "HEALTH"]

nfpa_bags = find_group(nfpa_words, unused_bags)
print("NFPA 704:", nfpa_bags)

for bag in nfpa_bags:
    unused_bags.remove(bag)


print("Remaining bags:", len(unused_bags))
print(unused_bags)


# Final Letter Extraction
# Uses the solved groups to collect all added and missing letters
# in emoji order and track their corresponding diamond positions.

groups = [
    (queen_words, queen_bags, ["?", "?", "?", "?"]),
    (compass_words, compass_bags, ["T", "R", "B", "L"]),
    (pigpen_words, pigpen_bags, ["T", "R", "B", "L"]),
    (barca_words, barca_bags, ["T", "R", "B", "L"]),
    (playstation_words, playstation_bags, ["T", "R", "B", "L"]),
    (madonna_words, madonna_bags, ["T", "R", "B", "L"]),
    (monopoly_words, monopoly_bags, ["T", "R", "B", "L"]),
    (baseball_words, baseball_bags, ["T", "R", "B", "L"]),
    (diamond_words, diamond_bags, ["T", "R", "B", "L"]),
    (altars_words, altars_bags, ["T", "R", "B", "L"]),
    (joystick_words, joystick_bags, ["T", "R", "B", "L"]),
    (dc_words, dc_bags, ["T", "R", "B", "L"]),
    (orchestra_words, orchestra_bags, ["T", "R", "B", "L"]),
    (cross_words, cross_bags, ["T", "R", "B", "L"]),
    (clock_words, clock_bags, ["T", "R", "B", "L"]),
    (ship_words, ship_bags, ["T", "R", "B", "L"]),
    (colorado_words, colorado_bags, ["T", "R", "B", "L"]),
    (india_words, india_bags, ["T", "R", "B", "L"]),
    (nfpa_words, nfpa_bags, ["T", "R", "B", "L"])
]

gained_letters = []
lost_letters = []
gain_positions = []
lost_positions = []

for words, group_bags, positions in groups:
    for word, bag, position in zip(words, group_bags, positions):
        result = check_match(word, bag)

        if result[0] == "+":
            gained_letters.append(result[1])
            gain_positions.append(position)

        elif result[0] == "-":
            lost_letters.append(result[1])
            lost_positions.append(position)

print("Gained:", "".join(gained_letters))
print("Lost:", "".join(lost_letters))
print("Gain positions:", "".join(gain_positions))
print("Lost positions:", "".join(lost_positions))



# FINAL PUZZLE EXPLANATION

# The gained letters spell "NEWEST ROUGH EXCHANGE."
# The lost letters spell "LEUVEN GHENT BRUSSELS,"
# identifying three cities in Belgium.

# These clues point toward Antwerp, Belgium, which
# is internationally known for its diamond industry.

# The rough-diamond exchange in Antwerp is the
# Antwerpsche Diamantkring.

# The final clue (11 12) indicates the lengths of
# the two words in the answer:
# Antwerpsche = 11 letters
# Diamantkring = 12 letters

# FINAL ANSWER: ANTWERPSCHE DIAMANTKRING