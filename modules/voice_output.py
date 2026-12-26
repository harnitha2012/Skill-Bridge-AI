import os
import tempfile

from gtts import gTTS


def speak_text(text):
    """
    Convert text to speech and play it.
    """

    tts = gTTS(
        text=text,
        lang="en",
        slow=False
    )

    temp_file = tempfile.NamedTemporaryFile(
        delete=False,
        suffix=".mp3"
    )

    temp_path = temp_file.name

    temp_file.close()

    tts.save(temp_path)

    os.startfile(temp_path)