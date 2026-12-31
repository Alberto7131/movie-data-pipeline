<p align="center"><img src=".github/banner.svg" width="100%" alt="Movie Data Pipeline: genres ranked by average rating"></p>

# Movie Data Pipeline

**100,000 movie ratings in, answers out.** A Python pipeline that takes the MovieLens files, looks up each film on OMDb, and loads everything into a database you can question with SQL.

> [!IMPORTANT]
> **You're welcome to read this code. To run, copy, change or share it, [ask me first](https://github.com/Shreyas3435/movie-data-pipeline/issues/new?title=Permission%20request&body=Who%20I%20am%3A%0A%0AWhat%20I%20want%20to%20use%3A%0A%0AWhat%20for%3A%0A).** It is not open source.
>
> **Want to help?** You can fork, run and change it to send a pull request. Start with [CONTRIBUTING.md](CONTRIBUTING.md).

## Guess before you look

These are real answers from a run on the first 100 films.

<details>
<summary><b>Which film has the highest average rating?</b> (at least 10 ratings)</summary>

**The Usual Suspects** (1995), with 4.24 from 204 ratings.
</details>

<details>
<summary><b>Which was rated by the most people: Toy Story, Braveheart or Seven?</b></summary>

**Braveheart**, with 237 ratings. Toy Story had 215 and Seven had 203.
</details>

<details>
<summary><b>Which genre do people rate highest?</b> (at least 100 ratings)</summary>

**Mystery**, at 4.02. War, Crime, Sci-Fi and Thriller follow, as in the banner.
</details>

## How it works

```mermaid
flowchart LR
    M["movies.csv"] --> T["Clean titles,<br/>split genres,<br/>add the decade"]
    O["OMDb API"] -->|"director, plot,<br/>box office"| T
    R["ratings.csv"] --> T
    T --> D[("SQLite<br/>movies.db")] --> Q["queries.sql"]
```

```mermaid
erDiagram
    movies ||--o{ ratings : "has"
    movies ||--o{ movie_genres : "is in"
    genres ||--o{ movie_genres : "groups"
```

It can be run again safely: each run clears the tables and loads them fresh. A film that OMDb doesn't know is kept and marked `N/A`.

## Run it, once you have permission

You need Python 3 and a free [OMDb API key](https://www.omdbapi.com/apikey.aspx). The two MovieLens files are already here.

```sh
pip install pandas requests sqlalchemy
python etl.py                      # builds movies.db
sqlite3 movies.db < queries.sql    # prints the answers
```

Put your key in `OMDB_API_KEY` near the top of `etl.py`. Without a working key it still finishes, minus the OMDb details.

<details>
<summary><b>Settings</b></summary>

Both are near the top of `etl.py`.

| Setting | Default | What it does |
|---|---|---|
| `MAX_MOVIES_TO_PROCESS` | 100 | How many films to load |
| `API_RATE_LIMIT_DELAY` | 0.3 seconds | Pause between OMDb calls. The free plan allows 1,000 a day |
</details>

<details>
<summary><b>Known problem</b></summary>

`run_queries.py` skips several queries with `near ".": syntax error`, because `queries.sql` has commands such as `.mode` that only the `sqlite3` program understands. Use the `sqlite3` command above.
</details>

## Credits

Ratings come from [MovieLens](https://grouplens.org/datasets/movielens/latest/) by GroupLens, and film details from [OMDb](https://www.omdbapi.com). Both keep their own terms. Built in November 2025 as a technical assessment.

## Want to use it?

Ask, and tell me what you have in mind.

- [Open a permission request](https://github.com/Shreyas3435/movie-data-pipeline/issues/new?title=Permission%20request&body=Who%20I%20am%3A%0A%0AWhat%20I%20want%20to%20use%3A%0A%0AWhat%20for%3A%0A) (public, with the questions filled in)
- Email [shreyass3435@gmail.com](mailto:shreyass3435@gmail.com) if you'd rather keep it private

Please wait for a yes before you use anything. The full terms are in [LICENSE](LICENSE).
