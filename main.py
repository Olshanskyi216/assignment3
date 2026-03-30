from googletrans import Translator

def TransLate(text, lang):
    translator = Translator()
    result = translator.translate(text, dest=lang)
    return result.text

def LangDetect(txt):
    translator = Translator()
    inf = translator.detect(txt)
    return f"Detected(lang={inf.lang}, confidence={inf.confidence})"

def CodeLang(lang):
    lang = lang.lower()

    if lang == "english":
        return "en"
    if lang == "ukrainian":
        return "uk"
    if lang == "german":
        return "de"
    if lang == "polish":
        return "pl"

    if lang == "en":
        return "english"
    if lang == "uk":
        return "ukrainian"
    if lang == "de":
        return "german"
    if lang == "pl":
        return "polish"

    return "unknown"


txt = input("Введіть текст: ")
lang = input("Введіть мову: ")

print(txt)

det = LangDetect(txt)
print(det)

tr = TransLate(txt, lang)
print(tr)

print(CodeLang(lang))