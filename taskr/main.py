import typer
from taskr.db import init_db
from taskr.commands.add import add
from taskr.commands.list import list_tasks
from taskr.commands.done import done
from taskr.commands.delete import delete

init_db()

app = typer.Typer()
app.command()(add)
app.command(name="list")(list_tasks)
app.command()(done)
app.command()(delete)


if __name__ == "__main__":
    app()
