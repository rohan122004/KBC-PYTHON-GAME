Rupay = 0
print("Deviyo or sajno, me hu apka pyaara rohan khatik")
print("Bahut Bahut swagat h apka mere is kbc mein")
print(input("kya aap taiyaar hein"))
print("Toh ye raha mera pehla sawal aapki screen pe")


kbc = ["1 : Which is the largest state of india", "2 : Who is the pm of india", "3 : Who is the cm of rajasthan", "4 : What is the Capital of India", "5 : What is the Capital of Rajasthan"]


#1st QUESTION
print (kbc[0])
print("A = M.P")
print("B = Rajasthan")
print("C = Punjab")
print("D = Maharastra")
question1= input("konsa state sabse bada h india mein")
if  question1 == "B" or question1 =="Rajasthan":
    print("Sahi jawab")
    Rupay+= 10000
else :
    print("aapne galat uttar chun liya")
    breakpoint

print("Abhi tak ki aapki", Rupay,"RUPAY Dhanrashi hui he")


print(input("kya aap taiyaar hein dusre question ke liye?"))
print("Toh ye raha mera dusra sawal apki screen ke uppar")

#2nd QUESTION
print(kbc[1])
print("A = Rahul Gandhi")
print("B = Soniya Gandhi")
print("C = Narendra Modi")
print("D = Amit Shah")
question2 = input("Desh ka pradhanmantri kon he")
if(question2 == "C" or question2 == "Narendra Modi"):
    print("Sahi jawab")
    Rupay+=20000
else:
    print("Galat jawab")
    Rupay-=5000

print("Abhi tak ki aapki", Rupay,"RUPAY Dhanrashi hui he")

print(input("kya aap taiyaar hein Tisre question ke liye?"))
print("Toh ye raha mera Tisra sawal apki screen ke uppar")

#3rd QUESTION
print(kbc[2])
print("A = Rahul Gandhi")
print("B = Soniya Gandhi")
print("C = Ashok Gehlot")
print("D = Bhajan Laal")
question2 = input("Desh ka pradhanmantri kon he")
if(question2 == "D" or question2 == "Bhajan Laal"):
    print("Sahi jawab")
    Rupay+=30000
else:
    print("Galat jawab")
    Rupay-=15000
print("Abhi tak ki aapki", Rupay,"RUPAY Dhanrashi hui he")

print(input("kya aap taiyaar hein fourth question ke liye?"))
print("Toh ye raha mera fourth sawal apki screen ke uppar")

#4th QUESTION
print(kbc[3])
print("A = Delhi")
print("B = Mumbai")
print("C = Rajasthan")
print("D = KOI BHI NHI")
question3 = input("Bharat ki rajdhani kya hai?")
if(question3 == "A" or question3 == "Delhi"):
    print("Sahi jawab")
    Rupay+=40000
else:
    print("ap har chukein hein")
    Rupay-=20000

print("Abhi tak ki aapki", Rupay,"RUPAY Dhanrashi hui he")


m =["What is the capital of Maharastra"]
(kbc.extend(m))

print(input("kya aap taiyaar hein fourth question ke liye?"))
print("Toh ye raha mera fourth sawal apki screen ke uppar")

print(kbc[4])
print("A = Jaipur")
print("B = Udaipur")
print("C = Jodhpur")
print("D = Jaisalmer")

question4 = input("Rajasthan ki rajdhani kya hein?")

if (question4=="A" or question4=="Jaipur"):
    print("Sahi jawab")
    Rupay+=50000
else:
    print("Apne galat uttar chun liya")
    Rupay+=-25000
print("Abhi tak ki aapki", Rupay,"RUPAY Dhanrashi hui he")