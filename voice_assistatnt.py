
## Install Required Packages
# pip install elevenlabs elevenlabs[pyaudio] python-dotenv


## Setting up ElevenLabs

AGENT_ID=agent_4401k1e3stbaf70bdszathfrnpbjid
API_KEY="sk_4d35fedb09f7895780307bfac436d210c2b9f4e7eb69ddd8"

## Setting up ElevenLabs

import os 
from dotenv import load_dotenv

load_dotenv()

AGENT_ID = os.getenv(" AGENT_ID")
API_KEY = OS.gentive("API_KEYS")

## Setting up ElevenLabs
## 2. Configure ElevenLabs Conversation API

from elevenlabs.client import ElevenLabs
from elevenlabs.conversational_ai.conversation import Conversation
from elevenlabs.conversation_ai.default_audio_interface import DefaultAudioInterface
from elevenlabs.type import ConversationConfig

user_name = "Alex"
schedule = "sales meeting with taipy 10:00; Gym with Aditya at 17:00"
prompt = f"you are a helpful assistant.your interlocutor has the following shedule{shedule}."
first_message = f"Hellow {user_name}, how i can help you today?"

Conversation_override = {
    "agent":{
        "prompt":{
            "prompt":prompt,
        },

    },
}

config = ConversationConfig(
    converesation_config_override = conversation_override,
    extra_body={},
    dynamic_variable={},
)

client= ElevenLabs(api_key=API_KEY)

conversation = Conversation(
    client,
    AGENT_ID,
    config=config,
    requires_auth=True,
    audio_interface=DefaultAudioInterface(),
)

## 3. Implement Callbacks for Responses

def print_agent_response(response):
    print(f"Agent{response}")

def print_interrupted_response(originial,corrected):
    print(f"Agent interrupted,truncated response:{corrected}")


def print_user_transcript(transcript):
    print(f"User:{transcript}")


## 4. Start the Voice Assistant Session

conversation = Conversation(
    client,
    config = config,
    reqires_auth=True,
    audio_interface=DefaultAudioInterface(),
    call_agent_response=print_agent_response,
    callback_agent_response_correct=print_interrupted_response,
    callback_user_transcript=print_user_transcript,
)

conversation.start_session()

# Running the Assistant

# python voice_assistant.py
