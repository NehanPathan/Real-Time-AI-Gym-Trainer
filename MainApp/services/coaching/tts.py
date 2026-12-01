class TextToSpeech:
    """Convert coaching feedback to MP3 audio using OpenAI's Speech API.

    OpenAI currently schedules gpt-4o-mini-tts to shut down on 2027-01-06;
    migrate this integration to the Realtime API before that date.
    """

    def __init__(self, openai_client, model="gpt-4o-mini-tts", voice="nova"):
        self.client = openai_client
        self.model = model
        self.voice = voice

    def speak(self, text, lang="en"):
        cleaned = (text or "").strip()
        if not cleaned:
            return None

        response = self.client.audio.speech.create(
            model=self.model,
            voice=self.voice,
            input=cleaned,
            response_format="mp3",
        )
        return response.read()
