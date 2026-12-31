import sqlite3
from contextlib import closing
from datetime import date

import pandas as pd

DB = "medilens.db"


def _connect():
    con = sqlite3.connect(DB)
    con.execute("CREATE TABLE IF NOT EXISTS results (person TEXT, taken_on TEXT, test TEXT, value REAL)")
    return con


def save(person, values):
    today = date.today().isoformat()
    with closing(_connect()) as con:
        con.execute("DELETE FROM results WHERE person = ? AND taken_on = ?", (person, today))  # same day = replace
        con.executemany("INSERT INTO results VALUES (?, ?, ?, ?)", [(person, today, t, v) for t, v in values.items()])
        con.commit()


def people():
    with closing(_connect()) as con:
        return [row[0] for row in con.execute("SELECT DISTINCT person FROM results ORDER BY person")]


def history(person, test):
    with closing(_connect()) as con:
        return pd.read_sql_query(
            "SELECT taken_on AS date, value FROM results WHERE person = ? AND test = ? ORDER BY taken_on",
            con, params=(person, test))
