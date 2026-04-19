# Tekstforenkler

A CLI tool that uses Claude AI to rewrite complex text at different reading levels — from primary school to professional. Built for teachers, healthcare workers, and anyone who needs to communicate complex information clearly.

**Author:** Hanne Emaus — informatics student (robotics & AI) at UiO, former medicine student and clinical nurse.

---

## Why I built this

Working in healthcare, I constantly had to translate medical language into something patients and families could understand. This tool automates that process using AI — and works for any domain, not just medicine.

## Reading levels

| Level | Target audience |
|---|---|
| 1 – Primary school | Ages 10–12, very simple language |
| 2 – Secondary school | Ages 13–16, no jargon |
| 3 – Upper secondary | Ages 16–19, some terminology with explanation |
| 4 – Professional | Keeps terminology, improves clarity and conciseness |

## Setup

```bash
pip install anthropic python-dotenv
```

Create a `.env` file:
```
ANTHROPIC_API_KEY=your-key-here
```

## Usage

```bash
python tekstforenkler.py
```

Paste your text, press Enter on an empty line, choose a level. Optionally save the result to a file.

## Example

**Input (medical):**
> Pasienten presenterte med akutt dyspné og bilateral krepitasjon ved auskultasjon, forenlig med venstre ventrikkelsvikt.

**Output (level 1 – primary school):**
> Pasienten hadde plutselig veldig vanskelig for å puste. Når legen lyttet til lungene med et stetoskop, hørte hun en knirkelyd på begge sider. Det tyder på at hjertet ikke pumper blodet godt nok rundt i kroppen.

## Skills demonstrated

- Anthropic Python SDK
- Multi-option CLI design
- File I/O
- Domain-specific prompt engineering
- Practical application of NLP for accessibility
