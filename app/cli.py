import typer
import csv
from sqlmodel import select
from app.database import create_db_and_tables, get_cli_session, drop_all
from app.models import *
from app.auth import encrypt_password

cli = typer.Typer()

@cli.command()
def initialize():
    with get_cli_session() as db:
        pass

@cli.command()
def test():
    with get_cli_session() as db:
        pass


if __name__ == "__main__":
    cli()