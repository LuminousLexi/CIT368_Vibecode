def get_zodiac_sign(month, day):
    """Determines the zodiac sign and returns a specific trait."""
    zodiac_data = [
        ("Capricorn", (12, 22), (1, 19), "Practical, ambitious, and disciplined."),
        ("Aquarius", (1, 20), (2, 18), "Innovative, independent, and humanitarian."),
        ("Pisces", (2, 19), (3, 20), "Compassionate, artistic, and intuitive."),
        ("Aries", (3, 21), (4, 19), "Adventurous, energetic, and courageous."),
        ("Taurus", (4, 20), (5, 20), "Reliable, patient, and practical."),
        ("Gemini", (5, 21), (6, 20), "Adaptable, curious, and quick-witted."),
        ("Cancer", (6, 21), (7, 22), "Compassionate, protective, and intuitive."),
        ("Leo", (7, 23), (8, 22), "Confident, generous, and charismatic."),
        ("Virgo", (8, 23), (9, 22), "Analytical, hardworking, and meticulous."),
        ("Libra", (9, 23), (10, 22), "Diplomatic, charming, and fair-minded."),
        ("Scorpio", (10, 23), (11, 21), "Passionate, resourceful, and determined."),
        ("Sagittarius", (11, 22), (12, 21), "Optimistic, adventurous, and philosophical.")
    ]
    
    # Special case for Capricorn spanning across the year-end
    if (month == 12 and day >= 22) or (month == 1 and day <= 19):
        return "Capricorn", "Practical, ambitious, and disciplined."

    for sign, start, end, trait in zodiac_data:
        if (month == start[0] and day >= start[1]) or (month == end[0] and day <= end[1]):
            return sign, trait

    #ai doesnt block invalid numbers such as a 13 or 300       
    return "Unknown", "A mysterious soul."

def main():
    print("--- Welcome to the Sign Explorer ---")
    name = input("Enter your first name: ").strip()
    
    try:
        month = int(input("Month of birth (1-12): "))
        day = int(input("Day of birth (1-31): "))

        #added a check to make sure it is a valid input
        if (1 <= month <=12 ) and (1<= day <= 31):        
            sign, trait = get_zodiac_sign(month, day)
        else:
            return print("thats not a month or day loser. Fix your numbers")
        
        print(f"\nHello, {name}!")
        print(f"Being a {sign}, you are likely {trait.lower()}")
        
    except ValueError:
        print("Please use numbers for the date.")

if __name__ == "__main__":
    main()