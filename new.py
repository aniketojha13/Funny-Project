import pandas as pd

print("WELCOME!!!\n")
print("*ENTER ANY NAME TO KNOW HIM*\n")
print("Mohit, Sumit, Vaibhav, Ayush, Shabd")
print("Ashish, Amit, Bhaskar, Aniket, Nikhil\n")

data = {
    'Student Name': ['Mohit', 'Sumit', 'Vaibhav', 'Ayush', 'Shabd', 'Ashish', 'Amit', 'Bhaskar', 'Aniket', 'Nikhil'],
    'Funny Ability': ['Joke telling', 'Comic timing', 'Pun-making', 'Prankster', 'Meme creating', 'Cool Attitude', 'Dead jokes', 'Joker', '-------', 'Flying in the Sky'],
    'Code Name': ['Gole', 'Doremon', 'Bebo', 'Mahesh', 'Meetha', 'KELI', 'Dark Fantasy', 'Jokesy', 'OG', 'Mosquito'],
    'Superpower': ['Muscle Power', 'Devil Smile', 'Ben Stokes', 'Nothing', 'Jaggery Behaviour', 'Being Supportive', 'Silent Killing machine', 'Innocent Thobda', '-------', 'His wings'],
    'Strength': ['Beast Body', 'Chemistry Period', 'Ashram', '522', '00', 'Mountain Dew', 'Balcony', 'Phekus', '-------', 'Light body'],
    'Source of Energy': ['Behisab khana', 'Tuglakabad', 'Rooh afja', 'Water bottle', 'Sweety Supari', 'Physique', 'Being too innocent', 'Sense Organ', '-------', 'Lean Body'],
    'Ambition': ['Dr. Hongkong', 'Mr. Mevla Maharaj', 'Dr. Gynecologist', 'Mr. Mariz', 'Mr. Barfi', 'Mr. Marinda', 'Redi wala', 'Mr. Udisha', '______', 'Flying Jatt'],
    'Birthday': ['28 October', '15 August', '24 November', '31 January', '11 May', '-------', '-------', '-------', '13 August', '29 February']
}

df = pd.DataFrame(data)
df.index = ['Mohit', 'Sumit', 'Vaibhav', 'Ayush', 'Shabd', 'Ashish', 'Amit', 'Bhaskar', 'Aniket', 'Nikhil']

while True:
    z = input("ENTER THE NAME (or type 'exit' to quit): ").strip().title()  
    
    if z == 'Exit':
        print("Exiting input loop... Thank you for using our program!")
        break
    
    if z in df.index:
        row = df.loc[z]
        print("\n", row, "\n")
        print("*Thanks For Using Our Code*\n")
        print("You Can Try Another One.\n")
    else:
        print("\nName not found! Please enter a valid name.\n")
