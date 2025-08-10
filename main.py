breachyear = 2013

def opts():
  topic = input("What would you like to learn more about? Enter the lowercase letter of the following options: \n(a) breach details, (b) organization's response, (c) reflection, or (d) none")
  
  while topic not in ["a", "b", "c", "d"]:
    print("Sorry, I didn't catch that. Choose one of the options listed.")
    topic = input("What would you like to learn more about? Enter the lowercase letter of the following options: \n(a) breach details, (b) organization's response, (c) reflection, or (d) none")
  if topic.lower() == "a":
    breachdetails()

  elif topic.lower() == "b":
    oresponse()

  elif topic.lower() == "c":
    reflection()

  elif topic.lower() == "d":
    print("Thank you for chatting with me!")

def sharetake():
  print("awesome! I'm glad you want to hear my take on this breach.\n")
  answ = input("What would you like to learn about? Enter the number of the following options: \n(1) Relation to CIA Triad, (2) My reaction or, (3) my advice")
  #checks if user input is valid
  while answ not in ["1", "2", "3"]:
    print("Sorry, I didn't catch that. Choose one of the options listed.")
    answ = input("What would you like to learn about? Enter the number of the following options: \n(1) Relation to CIA Triad, (2) My reaction or, (3) my advice")
    
  if answ == "1":
    ciatriad()
  elif answ == "2":
    reaction()
  elif answ == "3":
    advice()
 

def ciatriad():
  print("Because of this breach, I think that Yahoo failed to protect the confidentiality of their users' data.")
  print("For example, Hackers gained access to sensitive information, stealing the data of 3 billion users.")
  print("It is noted that this breach does not affect the integrity or availability of the data.\n")
  
  input("Press enter to continue\n")
  options()

def reaction():
  print("When reading about this security breach, I was surprised to learn that it had gone on for three years without being detected.\n")
  print("I think that this breach is a wake-up call for many companies to take data security more seriously.\n")

  input("Press enter to continue\n")
  options()

def advice():
  print("I believe that the Yahoo data breach was a wake-up call for many companies to take data security more seriously.\n")
  print("In order to prevent sensitive data being stolen, it is good to check the website 'Have I  Been Pwned?', testing different emails to see which have been comprimised.\n")
  print("In addition, it is important to use strong passwords and to enable two-factor authentication.\n")

  input("Press enter to continue\n")
  options()

def breachdetails():
  print("The breach was discovered in August 2014, and it was found that the attackers had gained access to the accounts of 3 billion users.\n")
  print("The attackers had access to the following information:\n")
  print("User names, emails, phone numbers, dates of birth, hashed passwords, and security questions and answers.\n")
  input("Press enter to continue\n")
  print("The attackers were able to access this information by stealing Yahoo's proprietary cookie generation code, allowing them to create fake cookies, going undetected for three years.\n")

  input("Press enter to continue\n")
  options()

def oresponse():
  print("The company paid a $117.5 million class-action settlement as well as a $35 million fine to the SEC (Securities and Exchange Commission).\n")
  print("Yahoo also paid an $80 million settlement to shareholders who sued when the company’s share price dropped in 2016. \n")

  input("press enter to continue\n")
  options()

def reflection():
  print("Reflecting on the breach, it is important to remember that data breaches can happen to anyone, and it is important to take steps to protect your own data.\n")
  print("It is also important to remember that data breaches can have long-term effects on both individuals and organizations.\n")

  input("press enter to continue\n")
  options()

def options():
  answer = input("Do you want to learn more about other options? Hear my take? or end the conversation?(use numbers 1, 2, or 3)\n")
  
  while answer not in ["1", "2", "3"]:
    print("Sorry, I didn't catch that. Choose one of the options listed.")
    answer = input("Do you want to learn more about other options? Hear my take? or end the conversation?(use numbers 1, 2, or 3)\n")
    
  if answer == "1":
    opts()
  elif answer == "2":
    sharetake()
  elif answer == "3":
    print("Thank you for chatting with me!")

def main():
  print("Hello! I'm Breachbot.")
  userName = input("What is your name?\n")
  print("Nice to meet you " + userName)

  #Recounts year of breach
  todaysYear = input("What year is it?\n")
  timePassed = int(todaysYear) - breachyear
  print("Wow! That means it has been " + str(timePassed) + " years since the 2013 Yahoo data breach!")

  #introduces breach
  print("\nThe 2013 Yahoo data breach is considered one of the largest breaches in history.")
  print("It affected 3 billion user accounts.")
  #Explains breach
  
  opts()
main()