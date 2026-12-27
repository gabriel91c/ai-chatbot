# AI Chatbot

[Exemple din prezentări](Exemple%20din%20prezentari/README.md)

Versiunea adaptată tratează mesajele complet necunoscute și ieșirea din terminal. Fragmentul complet al lecției 33 se află în code.txt.

## Referințe didactice

- Python 3.0 Lesson32 RO.pptx • slide-uri 3, 7, 8, 10, 11
- Python 3.0 Lesson33 RO.pptx • slide-uri 3, 14


Exemplu CLI bazat pe `CountVectorizer` și `MultinomialNB`. Modelul clasifică textul și alege un răspuns predefinit. Codul provine din `code.txt` (Python Middle, semestrul 2, lecția 33), iar setul demonstrativ are cele două intenții din slide-ul 3 al lecției 32.

```sh
python -m pip install -r requirements.txt
python chatbot.py
```

Încearcă `hello`, `goodbye` și `exit`. Implementarea de curs poate scrie intrările neclasificate în `unknown_inputs.txt`. Cele două intenții ilustrează fluxul de clasificare. Pentru portofoliu, adaugă exemple proprii, un set separat de evaluare și rezultate măsurabile.

## Verificare

Antrenare și predicții verificate pentru salut și vocabular necunoscut. Testele au fost făcute fără dispozitive fizice.
