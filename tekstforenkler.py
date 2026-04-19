"""
Tekstforenkler
==============
Tar inn kompleks faglig tekst og forenkler den til et valgt lesenivå.
Nyttig for helsepersonell, lærere og alle som formidler fagstoff.

Krever: pip install anthropic python-dotenv
Forfatter: Hanne Emaus
"""

import os
from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()

NIVÅER = {
    "1": ("barneskole", "Forklar som om du snakker til et 10-åring. Korte setninger, enkle ord, gjerne en analogi."),
    "2": ("ungdomsskole", "Forklar på ungdomsskolenivå. Unngå fagtermer, men du kan bruke enkle forklaringer."),
    "3": ("videregående", "Forklar på videregåendenivå. Du kan bruke noen fagtermer hvis du forklarer dem."),
    "4": ("fagperson", "Behold fagterminologi, men gjør teksten mer konsis og lettlest."),
}

SYSTEM = """Du er en ekspert på å forenkle komplekse tekster til ulike lesenivåer.
Du svarer alltid på norsk. Du beholder meningsinnholdet, men tilpasser språket til nivået du får beskjed om.
Svar kun med den forenklede teksten – ingen innledning eller kommentar."""


def forenkle(tekst: str, nivå_instruksjon: str) -> str:
    klient = Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))
    respons = klient.messages.create(
        model="claude-opus-4-5",
        max_tokens=1024,
        system=SYSTEM,
        messages=[{"role": "user", "content": f"{nivå_instruksjon}\n\nTekst:\n{tekst}"}]
    )
    return respons.content[0].text


def main():
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        print("FEIL: Sett ANTHROPIC_API_KEY i .env-filen.")
        return

    print("=" * 52)
    print("  Tekstforenkler  |  Skrevet av Hanne Emaus")
    print("=" * 52)
    print("\nLim inn teksten du vil forenkle (avslutt med en tom linje):\n")

    linjer = []
    while True:
        linje = input()
        if linje == "":
            break
        linjer.append(linje)

    if not linjer:
        print("Ingen tekst oppgitt.")
        return

    tekst = "\n".join(linjer)

    print("\nVelg lesenivå:")
    for k, (navn, _) in NIVÅER.items():
        print(f"  {k}. {navn.capitalize()}")

    valg = input("\nNivå (1-4): ").strip()
    if valg not in NIVÅER:
        print("Ugyldig valg.")
        return

    navn, instruksjon = NIVÅER[valg]
    print(f"\nForenkler til {navn}-nivå...\n")
    print("-" * 52)
    resultat = forenkle(tekst, instruksjon)
    print(resultat)
    print("-" * 52)

    lagre = input("\nLagre til fil? (j/n): ").strip().lower()
    if lagre == "j":
        filnavn = f"forenklet_{navn}.txt"
        with open(filnavn, "w", encoding="utf-8") as f:
            f.write(f"Originaltekst:\n{tekst}\n\n")
            f.write(f"Forenklet ({navn}):\n{resultat}\n")
        print(f"Lagret til {filnavn}")


if __name__ == "__main__":
    main()
