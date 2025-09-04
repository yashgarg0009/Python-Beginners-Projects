"""
⚠️ IMPORTANT NOTE ⚠️

The code below was originally capable of logging into a real Instagram account 
and following anyone using the 'instabot' library. 

Earlier, Instagram allowed such automation through third-party libraries, 
but due to privacy & security concerns, Instagram has now removed such activity, 
secured their APIs, and updated their terms & conditions. 

👉 Result: This code will NOT work anymore in 2025.
It is only shown here for **educational/demo purposes** to understand how 
automation scripts looked like in the past.

"""
# --------------------------------------------------------------------------------
"""
from instabot import Bot

bot = Bot()
username = input("Enter Your Username : ")
password = input("Enter Your Password : ")
bot.login(username, password)

print("You Have Succesfully Login to your instagram ✅")
print("Lets follow someone on instagram :)")

followusername = input("Enter any or your friend's username to follow them 😊 : ")
bot.follow(followusername)

"""

# but we can take a fake experience for fun using this code 😂

def fake_instabot():
    username = input("Enter Your Username: ")
    password = input("Enter Your Password: ")
    
    print(f"✅ Successfully logged in as {username}!")
    print("Lets follow someone on Instagram :)")
    
    follow_username = input("Enter any friend's username to follow 😊: ")
    print(f"🎉 Successfully followed {follow_username}")

fake_instabot()
