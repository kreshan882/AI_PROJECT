import boto3

# 1. Textract சேவையை இணைக்கவும்
textract = boto3.client('textract', region_name='us-east-1')

# 2. நீங்கள் படிக்க விரும்பும் டாக்குமெண்ட் படம் (Image)
# (இங்கே உங்கள் டாக்குமெண்டின் பைட்களை (Bytes) அனுப்ப வேண்டும்)
with open("AWS_Findamental/aws_cert.jpg", "rb") as image_file:
    image_bytes = image_file.read()

# 3. Textract API-ஐ அழைத்து எழுத்துக்களைப் படிக்கச் சொல்லவும்
response = textract.detect_document_text(
    Document={'Bytes': image_bytes}
)

# 4. கிடைத்த முடிவுகளில் இருந்து எழுத்துக்களை மட்டும் அச்சிடவும்
for item in response['Blocks']:
    if item['BlockType'] == 'LINE':
        print(item['Text'])