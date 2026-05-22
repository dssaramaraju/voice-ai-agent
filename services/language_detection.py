from langdetect import detect


def detect_language(text):

    # =========================
    # HINDI DETECTION
    # =========================

    for char in text:

        # Hindi Unicode Range
        if '\u0900' <= char <= '\u097F':

            return "hi"

    # =========================
    # TAMIL DETECTION
    # =========================

    for char in text:

        # Tamil Unicode Range
        if '\u0B80' <= char <= '\u0BFF':

            return "ta"

    # =========================
    # DEFAULT LANGUAGE DETECT
    # =========================

    try:

        return detect(text)

    except:

        return "en"