import typer

app = typer.Typer()

@app.command()
def hello(name: str):
    print(f"{name} is a beautiful name!")

@app.command()
def goodbye(name:str, formal: bool = False):
    if formal:
        print(f"Kashikomarimashita {name} san. Yoi ichinichi yo!")
    else:
        print(f"Jaa, sayounara {name}")

if __name__ == "__main__":
    app()
