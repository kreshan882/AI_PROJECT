import boto3

# 1. AWS Polly சேவையை இணைக்கவும்
polly = boto3.client('polly', region_name='ap-southeast-1')

# 2. மாற்ற வேண்டிய உரை, இன்ஜின் மற்றும் குரல் விவரங்கள்
response = polly.synthesize_speech(
    Text='Hi how are u kreshan?',
    Engine='neural',         # இந்த வரியை கண்டிப்பாக சேர்க்க வேண்டும்!
    OutputFormat='mp3',
    VoiceId='Liam'       # 'Valluvar ' என்று ஸ்பேஸ் இருக்கக் கூடாது
)

# 3. ஒலியை சேமிக்கவும்
if "AudioStream" in response:
    with open("AWS_Findamental/welcome_tamil.mp3", "wb") as file:
        file.write(response["AudioStream"].read())
    print("successfull")