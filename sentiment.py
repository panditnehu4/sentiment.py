from textblob import TextBlob

while True:

    print("\n================================")
    print(" AI SENTIMENT ANALYSIS PROJECT ")
    print("================================")

    text = input("\nEnter a sentence: ")

    analysis = TextBlob(text)

    polarity = analysis.sentiment.polarity

    print("\nSentiment Score:", polarity)

    if polarity > 0:
        print("Result: Positive 😊")

    elif polarity < 0:
        print("Result: Negative 😔")

    else:
        print("Result: Neutral 😐")

    choice = input("\nDo you want to check another sentence? (yes/no): ")

    if choice.lower() == "no":
        print("\nThank You!")
        break
