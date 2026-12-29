import boto3

# 1. AWS Comprehend சேவையை இணைக்கவும்
comprehend = boto3.client(service_name='comprehend', region_name='us-east-1')

# 2. நாம் பரிசோதிக்க வேண்டிய வாடிக்கையாளர் கருத்து
text_to_analyze = "I am kreshan so happy with this service! It works perfectly."

# 3. Sentiment-ஐக் கண்டறியும் API-ஐ அழைக்கவும்
response = comprehend.detect_sentiment(Text=text_to_analyze, LanguageCode='en')
language_response = comprehend.detect_dominant_language(Text=text_to_analyze)
# 4. முடிவை அச்சிடவும்
print("(Sentiment):", response['Sentiment'])
print("(Language):", language_response['Languages'])
# இது "POSITIVE" என்று விடையைத் தரும்!