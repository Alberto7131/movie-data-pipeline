import sqlite3


def _iter_sql_statements(sql_text):
    """Yield complete SQL statements, ignoring sqlite3 CLI dot-commands."""
    buffer = []
    for line in sql_text.splitlines(keepends=True):
        if line.lstrip().startswith("."):
            continue
        buffer.append(line)
        candidate = "".join(buffer)
        if sqlite3.complete_statement(candidate):
            statement = candidate.strip()
            if statement:
                yield statement
            buffer.clear()

    trailing = "".join(buffer).strip()
    if trailing:
        yield trailing


def run_queries(db_path, queries_path):
    with sqlite3.connect(db_path) as conn:
        c = conn.cursor()
        with open(queries_path, "r", encoding="utf-8") as f:
            sql = f.read()

        for query in _iter_sql_statements(sql):
            print(f"Running query:\n{query}\n")
            try:
                c.execute(query)
                result = c.fetchall()
                for row in result:
                    print(row)
            except Exception as e:
                print(f"Error: {e}")
            print("-" * 40)


if __name__ == "__main__":
    run_queries("movies.db", "queries.sql")
