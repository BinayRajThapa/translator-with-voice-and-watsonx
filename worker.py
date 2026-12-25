
# Import required libraries
from ibm_watsonx_ai.foundation_models import ModelInference
from ibm_watsonx_ai import Credentials
from ibm_watsonx_ai.foundation_models.schema import TextChatParameters
import requests


# Define the project ID
PROJECT_ID = "skills-network"


# Define the credentials
credentials = Credentials(
    url="https://us-south.ml.cloud.ibm.com"
)


# Specify the model ID
model_id = "mistralai/mistral-small-3-1-24b-instruct-2503"


# Define model parameters
parameters = TextChatParameters(
    temperature=0,
    max_tokens=1024
)


# Initialize the LLM
model = ModelInference(
    model_id=model_id,
    params=parameters,
    credentials=credentials,
    project_id=PROJECT_ID
)


# Speech-to-text function
def speech_to_text(audio_binary):

    # Set up Watson Speech-to-Text API URL
    base_url = 'https://sn-watson-stt.labs.skills.network'
    api_url = base_url + '/speech-to-text/api/v1/recognize'

    # Set up parameters
    params = {
        'model': 'en-US_Multimedia',
    }

    # Send HTTP POST request
    response = requests.post(
        api_url,
        params=params,
        data=audio_binary
    ).json()

    # Extract the transcription
    text = 'null'

    while bool(response.get('results')):
        print('Speech-to-Text response:', response)

        text = response.get('results').pop().get(
            'alternatives'
        ).pop().get('transcript')

        print('Recognised text:', text)
        return text

    return text


# Text-to-speech function
def text_to_speech(text, voice=""):

    # Set up Watson Text-to-Speech API URL
    base_url = 'https://sn-watson-tts.labs.skills.network'
    api_url = base_url + '/text-to-speech/api/v1/synthesize?output=output_text.wav'

    # Add the selected voice if provided
    if voice != "" and voice != "default":
        api_url += "&voice=" + voice

    # Set up request headers
    headers = {
        'Accept': 'audio/wav',
        'Content-Type': 'application/json',
    }

    # Set up request body
    json_data = {
        'text': text,
    }

    # Send HTTP POST request
    response = requests.post(
        api_url,
        headers=headers,
        json=json_data
    )

    print('Text-to-Speech response:', response)

    return response.content


# Watsonx message processing function
def watsonx_process_message(user_message):
    messages = [
        {
            "role": "user",
            "content": user_message
        }
    ]

    response = model.chat(
        messages=messages
    )

    print("Watsonx response:", response)

    return response["choices"][0]["message"]["content"]