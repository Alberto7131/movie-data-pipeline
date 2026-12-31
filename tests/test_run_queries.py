from pathlib import Path
import sqlite3
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from run_queries import run_queries


def test_run_queries_executes_queries_sql_without_dot_command_errors(tmp_path, capsys):
    db_path = tmp_path / "movies.db"
    schema_sql = (ROOT / "schema.sql").read_text(encoding="utf-8")

    with sqlite3.connect(db_path) as conn:
        conn.executescript(schema_sql)
        conn.execute(
            """
            INSERT INTO movies (
                movieId, title, clean_title, year, decade, genres,
                Director, Plot, BoxOffice, BoxOfficeParsed, Runtime, Country, imdbRating
            ) VALUES (
                1, 'Test Movie (2020)', 'Test Movie', 2020, 2020, 'Drama',
                'Jane Doe', 'A test plot.', '$1,000,000', 1000000, '120 min', 'USA', '8.5'
            )
            """
        )
        conn.execute("INSERT INTO genres (genre_id, genre_name) VALUES (1, 'Drama')")
        conn.execute("INSERT INTO movie_genres (movie_id, genre_id) VALUES (1, 1)")
        for user_id in range(1, 12):
            conn.execute(
                "INSERT INTO ratings (userId, movieId, rating, timestamp) VALUES (?, 1, 4.5, 1700000000)",
                (user_id,),
            )
        conn.commit()

    run_queries(str(db_path), str(ROOT / "queries.sql"))
    out = capsys.readouterr().out

    assert "Error:" not in out
    assert out.count("Running query:") == 9
    assert "('Movies', 1)" in out
