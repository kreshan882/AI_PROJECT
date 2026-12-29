import boto3

# 1. AWS Lex Runtime சேவையை இணைக்கவும்
# (சிங்கப்பூர் ரீஜியன் 'ap-southeast-1' பயன்படுத்தப்படுகிறது)
lex_client = boto3.client('lexv2-runtime', region_name='us-east-1')

try:
    # 2. சாட்பாட்டிற்கு ஒரு மெசேஜ் அனுப்பவும்
    response = lex_client.recognize_text(
        botId='JVCSFJ2900',           # chatbot_kre
        botAliasId='TSTALIASID',     # பாட்டின் வெர்ஷன் ஐடி
        localeId='en_US',               # மொழி (உதாரணத்திற்கு ஆங்கிலம்)
        sessionId='kreshan_session_01', # பயனரின் தனிப்பட்ட செஷன் ஐடி
        text='open account' # பயனர் டைப் செய்த மெசேஜ்
    )

    # 3. சாட்பாட் நமக்குத் தரும் பதிலை அச்சிடவும்
    messages = response.get('messages', [])
    for msg in messages:
        print("Bot Response:", msg['content'])

except Exception as e:
    print(f"Error occurred: {e}")


#Aws->chatbot-> create les [chatbot_kre | id: JVCSFJ2900]
#               create intent [Sample q | Sample anser]