import random
import math

characters = [
    "Tsubaki", "Sazanka", "Asagao", "Rindou",
    "Tachiaoi", "Higuruma", "Hagi",
    "Shion", "Suzuran", "Ajisai",
    "Fuki", "Itadori", "Ume",
    "Kagetsu", "Mukuge", "Hototogisu",
    "Higiri", "Suzushiro", "Hasu",
    "Uikyou", "Kikyou",
    "Hinagiku", "Kibushi", "Oniyuri",
    "Benisumomo", "Mizubashou", "Touwata",
    "Mokuren", "Housenka", "Tsuwabuki",
    "Sumire", "Azami", "Tanpopo",
    "Dokudami", "Aogiri", "Shakuyaku",
    "Hana", "Konoha"
]

def randomChar():
    return characters[random.randint(0, len(characters) - 1)]

teams = [
    "Team Dog", "Team Rat", "Team Ox",
    "Team Tiger", "Team Rabbit", "Team Dragon",
    "Team Snake", "Team Horse", "Team Sheep",
    "Team Monkey", "Team Rooster", "Team Boar"
]

def randomTeam():
    return teams[random.randint(0, len(teams) - 1)]

months = [
    "January", "February", "March",
    "April", "May", "June",
    "July", "August", "September",
    "October", "November", "December"
]

def randomDate():
    month = months[random.randint(0, len(months) - 1)]
    day = 0
    match month:
        case "January":
            day = random.randint(1, 31)
        case "February":
            day = random.randint(1, 29)
        case "March":
            day = random.randint(1, 31)
        case "April":
            day = random.randint(1, 30)
        case "May":
            day = random.randint(1, 31)
        case "June":
            day = random.randint(1, 30)
        case "July":
            day = random.randint(1, 31)
        case "August":
            day = random.randint(1, 31)
        case "September":
            day = random.randint(1, 30)
        case "October":
            day = random.randint(1, 31)
        case "November":
            day = random.randint(1, 30)
        case "December":
            day = random.randint(1, 31)
    date = month
    if day == 11:
        date = date + " 11th"
    elif day == 12:
        date = date + " 12th"
    elif day ==  13:
        date = date + " 13th"
    else:
        match (day - (math.floor(day/10) * 10)):
            case 1:
                date = date + " 1st"
            case 2:
                date = date + " 2nd"
            case 3:
                date = date + " 3rd"
            case _:
                date = date + " " + str(day) + "th"
    return date

def randomSize():
    cm = random.randint(133, 172)
    inches = round(cm / 2.54)
    feet = math.floor(inches / 12)
    remin = inches - (feet * 12)
    remin = remin
    return str(cm) + "cm " + str(feet) + "\'" + str(remin) + "\""

likes = [
    "Good Kids", "Nee-sama (Tsubaki)", "Food", "Mask",
    "Sense of Accomplishment", "Anthing fun", "Quiet Places",
    "Ajisai", "Ajisai", "Suzuran", "Shion",
    "Go", "Fuki", "Ume", "Itadori",
    "Singing", "Kagetsu's Singing", "Kagetsu's Singing",
    "Justice", "Lively Places", "Drawing Pictures",
    "Kikyou", "Uikyou", "Watching Fights",
    "Her Cuteness", "Hinagiku's Cuteness", "Hinagiku", "Kibushi", "Meat",
    "Training Alone", "Reading", "Training",
    "Days Off", "Fish Bones", "Go",
    "People Who Work Diligently", "Sumire", "Spike Justu\*",
    "Find the Way Justu\*", "Power", "Running"
]

def randomLike():
    return likes[random.randint(0, len(likes) - 1)]

dislikes = [
    "Bad Kids", "Overly Friendly People", "Hunger", "Being Busy",
    "Sudden Rain", "Dark Places", "Feeling of Expectation Towards Herself",
    "Mushrooms", "Hairy Caterpillars", "Being Pampered",
    "People Who Don't Listen", "Studying", "Swimming",
    "Bugs", "Centipedes", "Noisy People",
    "Half-Hearted People", "People Who Say Trivial Things", "Violence",
    "People Who Get in the Way of the Two of Them",
    "Things That Are Cuter Than Her", "Hinagiku's Opponents", "Vegetables",
    "People Who Talk Alot", "Bugs", "The Cold",
    "Fights", "Sazanka", "Learning in Class",
    "Insincere People", "Plans", "Angry Sumire",
    "Being Made Fun Of", "Being Made Fun Of", "Being Called Stupid"
]

def randomHate():
    return dislikes[random.randint(0, len(dislikes) - 1)]

jutsus = [
    "All of them", "Smokescreen Jutsu", "None", "Come Here Jutsu",
    "Martial Arts", "Martial Arts", "Concealment Jutsu",
    "Martial Arts", "Archery", "Still in Training",
    "Thread Jutsu", "Speed Jutsu", "Cooking",
    "Singing Jutsu", "Drum", "Martial Arts", "Kusarigama",
    "Whirlwind Jutsu", "Intuition", "Directional Distortion Jutsu",
    "Sleep Bell Jutsu", "Hypnosis", "Transformation Jutsu", "Shadow Step Jutsu",
    "Almost all of them", "Traps", "Invisibility Jutsu",
    "Medical Treatment Jutsu", "Shuriken Clone", "Medical Treatment Jutsu",
    "Transparency Jutsu", "Escape Jutsu", "Spike Jutsu",
    "Find the Way Jutsu", "Iai", "Knock Down"
]

def randomJutu():
    return jutsus[random.randint(0, len(jutsus) - 1)]

print(randomChar())
print(randomTeam())
print(randomDate())
print(randomSize())
print(randomLike())
print(randomHate())
print(randomJutu())
