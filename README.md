# Babel Fish – AI-Powered Universal Language Translator

Babel Fish is an AI-powered language translation application that combines Large Language Models (LLMs), Speech-to-Text (STT), and Text-to-Speech (TTS) technologies to provide an interactive translation experience.

The application allows users to enter text or speak through a microphone, receive AI-generated translations using IBM watsonx.ai, and listen to the translated response using IBM Watson Text-to-Speech.

This project was developed as part of the **IBM AI Developer Professional Certificate** on Coursera.

## Project Overview

Babel Fish demonstrates how Generative AI and speech technologies can be integrated into a Flask-based web application to create a voice-enabled language translator.

The application uses the Mistral Small 3.1 model through IBM watsonx.ai to process user messages and generate translations. IBM Watson Speech-to-Text recognizes spoken input, while IBM Watson Text-to-Speech converts the generated response into audio.

## Features

- **AI-Powered Translation:** Uses IBM watsonx.ai and the Mistral Small 3.1 model to generate translations.
- **Speech-to-Text:** Converts spoken input into text using IBM Watson Speech-to-Text.
- **Text-to-Speech:** Converts translated responses into speech using IBM Watson Text-to-Speech.
- **Multiple Voice Options:** Allows users to select different available voices.
- **Interactive Chat Interface:** Displays user messages and AI-generated responses in a conversational interface.
- **Voice-Based Interaction:** Supports microphone input and audio responses.
- **Flask Backend:** Handles communication between the frontend and AI services.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| HTML5 | Frontend structure |
| CSS3 | Frontend styling |
| JavaScript | Frontend interaction |
| IBM watsonx.ai | AI-powered translation |
| Mistral Small 3.1 | Large Language Model |
| IBM Watson Speech-to-Text | Speech recognition |
| IBM Watson Text-to-Speech | Speech generation |
| IBM watsonx.ai SDK | Integration with watsonx.ai |
| Requests | HTTP API communication |

## Application Screenshots

### 1. Application Interface

The main interface of the Babel Fish application, where users can enter messages and select their preferred voice.

![Application Interface](screenshots/application_interface.png)

### 2. Spanish Translation Test

The first test demonstrates AI-powered translation from English into Spanish using IBM watsonx.ai.

![Spanish Translation Test](screenshots/testing1.png)

### 3. French and German Translation and Voice Test

The final screenshot demonstrates translations into French and German, along with the application's text-to-speech functionality and voice selection.

![French and German Translation Test](screenshots/testing2.png)

## How the Application Works

The application follows a simple workflow:

1. **User Input:** The user enters a message through the chat interface or speaks using the microphone.
2. **Speech Recognition:** If the user provides voice input, IBM Watson Speech-to-Text converts the audio into text.
3. **AI Processing:** The Flask backend sends the user's message to IBM watsonx.ai.
4. **Translation Generation:** The Mistral Small 3.1 model processes the request and generates the translated response.
5. **Speech Generation:** The generated response is passed to IBM Watson Text-to-Speech.
6. **Audio Response:** The application displays the translated text and plays the generated audio.


## Running the Application

**Important:** This project was developed and tested in the IBM Skills Network Labs environment. It relies on the lab-provided IBM watsonx.ai configuration and hosted Watson Speech-to-Text and Text-to-Speech services.

The application is intended to run in that environment and is not configured as a standalone local or production deployment.

### 1. Open IBM Skills Network Labs

Open the Skills Network Lab environment and access the project terminal.

### 2. Navigate to the Project Directory

```bash
cd /home/project/translator-with-voice-and-watsonx
```

### 3. Activate the Virtual Environment

```bash
source my_env/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Start the Flask Application

```bash
python server.py
```

### 6. Open the Application

Open the application preview using port **8000** in the Skills Network environment.

You can now enter text, request translations, select available voices, and test microphone-based input.

## Important Notes

- This project was developed **strictly for educational and learning purposes** as part of the IBM AI Developer Professional Certificate.
- The application is designed to run within the **IBM Skills Network Labs environment**.
- It uses lab-provided watsonx.ai configuration and Skills Network-hosted Speech-to-Text and Text-to-Speech services.
- The project is not configured for independent local execution or production deployment.
- Running the application outside Skills Network Labs would require appropriate service configuration, credentials, and compatible endpoints.

## Learning Outcomes

Through this project, I gained practical experience in:

- Integrating Large Language Models into Python applications.
- Working with IBM watsonx.ai and foundation models.
- Implementing Speech-to-Text functionality.
- Implementing Text-to-Speech functionality.
- Building REST API endpoints using Flask.
- Connecting frontend JavaScript with backend Python services.
- Combining Generative AI and speech technologies into a single application.

## Acknowledgements

This project was completed as part of the **IBM AI Developer Professional Certificate** offered through Coursera.

Special thanks to IBM and the Skills Network Labs platform for providing the learning materials and development environment.

---

**Developed for educational purposes by Binaya Raj Thapa.**