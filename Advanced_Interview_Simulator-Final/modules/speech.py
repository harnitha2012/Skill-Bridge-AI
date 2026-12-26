
import speech_recognition as sr


def record_and_transcribe():
    """
    Record a longer interview answer from the microphone
    and convert speech to text.
    """

    recognizer = sr.Recognizer()

    # --------------------------------------------------
    # Recognition settings
    # --------------------------------------------------

    # How long silence must continue before SpeechRecognition
    # considers the sentence finished.
    recognizer.pause_threshold = 2.5

    # Minimum audio energy required to consider something speech.
    recognizer.energy_threshold += 50

    # Automatically adjust for background noise.
    recognizer.dynamic_energy_threshold = False

    with sr.Microphone() as source:

        print("\nListening...")

        # Give the microphone a moment to measure
        # the surrounding noise.
        recognizer.adjust_for_ambient_noise(
            source,
            duration=1
        )

        print("Speak your complete answer.")
        print("The system will wait for a longer pause.")

        try:

            audio = recognizer.listen(
                source,
                timeout=10,
                phrase_time_limit=120
            )

        except sr.WaitTimeoutError:

            print("No speech detected.")

            return ""

    print("Processing your answer...")

    try:

        text = recognizer.recognize_google(
            audio
        )

        return text

    except sr.UnknownValueError:

        print(
            "Speech was detected, but the words "
            "could not be understood."
        )

        return ""

    except sr.RequestError as error:

        raise RuntimeError(
            f"Speech recognition service error: {error}"
        )

