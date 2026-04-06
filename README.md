# Agent VS Wordle

![Agent VS Wordle demo](./AgentVsWordle.gif)

Agent VS Wordle is a browser-based demonstration of AI LLM models playing Wordle through tool calls.

The page lets you connect an OpenAI-compatible endpoint, generate a Wordle board, and watch a model reason through guesses step by step. It is built to make model behavior visible: you can see the board state, action log, live reasoning trace, tool calls, and run log while the AI plays.

## What It Demonstrates

- Tool-driven Wordle play by an LLM
- Side-by-side visualization of board state and model activity
- Live reasoning and action tracing during each run
- Compatibility with both local and hosted OpenAI-style backends

## Try It

You can use either of these model backends:

- `OpenRouter`
- `llama.cpp`

Open `index.html` in a browser, configure your endpoint, generate a board, and press `Start AI`.

## Files

- `index.html`: the full single-page app
- `AgentVsWordle.gif`: demo animation for the project page
- `words/`: word lists used for future validation and length-based word buckets

## Notes

- The current UI is designed for experimenting with model behavior, not for strict competitive Wordle play.
- The repository includes 5-13 letter word buckets, with the 5-letter list intended for Wordle-related validation work.
