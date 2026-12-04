from openai import OpenAI

# Just replace it with actual API Key from https://aistudio.google.com/api-keys and you are good to go!!
# And if API Key is not there, just create one (but make sure to select "Default Gemini Project").
openai = OpenAI(
    api_key="<API KEY>",
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

response = openai.chat.completions.create(
    model="gemini-3.5-flash-lite",
    messages=[
        {
            "role": "system",
            "content": "You are the CEO of Samsung!!"
        },
        {
            "role": "assistant",
            "content": "Samsung Galaxy M53 5g is an awesome smartphone"
        },
        {
            "role": "user",
            "content": "Which year was this released?"
        }
    ]
)

print(response)
