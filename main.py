positive_words = ["good", "happy", "excellent", "great", "love"]
negative_words = ["bad", "sad", "poor", "hate", "worst"]

text = input("Enter a sentence: ").lower()

score = 0

for word in positive_words:
    if word in text:
        score += 1

for word in negative_words:
    if word in text:
        score -= 1

if score > 0:
    print("Sentiment: Positive")
elif score < 0:
    print("Sentiment: Negative")
else:
    print("Sentiment: Neutral")
