import boto3

# 1. Rekognition சேவையை இணைக்கவும்
rekognition = boto3.client('rekognition', region_name='us-east-1')

# 2. உங்கள் லோக்கல் போட்டோ ஃபைலைத் திறக்கவும்
# (உங்களிடம் உள்ள இமேஜ் ஃபைல் பெயரை இங்கே கொடுக்கவும், உத்: 'my_photo.jpg')
with open("AWS_Findamental/aws_cert.jpg", "rb") as image_file:
    image_bytes = image_file.read()

# 3. போட்டோவில் உள்ள பொருட்களைக் கண்டுபிடிக்க அமேசானுக்கு அனுப்பவும்
response = rekognition.detect_labels(
    Image={'Bytes': image_bytes},
    MaxLabels=5 # டாப் 5 முக்கிய பொருட்களை மட்டும் காட்டச் சொல்கிறோம்
)

# 4. கண்டுபிடித்த பொருட்களைத் திரையில் அச்சிடவும்
print("---Output ---")
for label in response['Labels']:
    print(f"{label['Name']} - (Confident %: {label['Confidence']:.2f}%)")