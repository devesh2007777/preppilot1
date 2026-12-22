# PrepPilot
<Upload any PDF of notes and ask questions. Every answer cites the page it came from,
and it says "Not in my notes" instead of guessing.>

## How it works
1. `ingest.py`: <what it does to the PDF, in your words>
2. `ask.py` (search): <how it finds the right cards>
3. `ask.py` (answer): <how the AI answers and why it cites pages>

## Run it
```
pip install -r requirements.txt
```
- Create a `.env` file with `GROQ_API_KEY=your_key`
- Make a `data/` folder and put a text-based PDF in it
```
python ingest.py
python ask.py
```

## What I learned
<2 lines: e.g. why chunks overlap, why the top score is not always the best card>








