# rag-project-henbach — BirdRAG

Навчальна RAG-система (Retrieval-Augmented Generation), що відповідає на запитання про птахів
за статтями Simple English Wikipedia з посиланнями на джерела.

Курс «Технології розробки гібридних систем штучного інтелекту», ХНУРЕ, 2026.
Автор: Геньбач Роман, гр. ІПЗм-26-2.

## Сценарій використання

Користувач — орнітолог-аматор, школяр або студент-біолог, який хоче швидко дізнатися факт про
конкретний вид або групу птахів і бачити, звідки цей факт узято. Запитання ставляться
англійською мовою через командний рядок, наприклад:

- *What does the common raven eat?*
- *How can I tell a rook from a carrion crow?*
- *Which birds of New Zealand cannot fly?*

Гарна відповідь коротка, спирається лише на знайдені уривки й цитує їх. Якщо в корпусі немає
потрібної інформації або запитання не про птахів, система відмовляється відповідати.

Корпус: статті категорії Birds із Simple English Wikipedia (набір `wikimedia/wikipedia`,
конфігурація `20231101.simple`), ліцензія CC BY-SA 4.0.

## Встановлення

1. Python 3.12 — https://www.python.org/downloads/ (позначити «Add python.exe to PATH»).
2. Ollama — https://ollama.com/download, потім завантажити модель:
   ```
   ollama pull qwen2.5:7b
   ```
3. Залежності проєкту:
   ```
   git clone https://github.com/NureHenbachRoman/rag-project-henbach.git
   cd rag-project-henbach
   py -3.12 -m venv .venv
   .venv\Scripts\Activate.ps1        # Linux/macOS: source .venv/bin/activate
   pip install datasets sentence-transformers chromadb rank-bm25 ollama
   ```
