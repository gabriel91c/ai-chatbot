# AI Chatbot

Am construit un chatbot de terminal care recunoaște saluturile și formulele de rămas-bun în engleză. Clasificatorul folosește frecvența cuvintelor pentru a alege intenția.

```mermaid
flowchart LR
    A["Text"] --> B["CountVectorizer"] --> C["MultinomialNB"] --> D["Răspuns"]
```

## Configurare și utilizare

Încearcă `hello`, `goodbye` și `exit`. Am separat expresiile de antrenare și răspunsurile în `intents.json`. Mesajele necunoscute ajung în `unknown_inputs.txt` pentru analiză.

Într-un mediu virtual Python 3.12, din directorul proiectului, rulează

```sh
python -m pip install -r requirements.txt
python chatbot.py
```

## Verificare

Antrenare și predicții verificate pentru salut și vocabular necunoscut.
