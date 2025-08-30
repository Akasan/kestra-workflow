import pandas as pd
import click


@click.command()
@click.argument("input_file", type=str)
@click.argument("output_file", type=str)
def main(input_file, output_file):
    df = pd.read_csv(input_file)
    df.dropna(axis=1, inplace=True)
    df.drop(columns=["Ticket"], inplace=True)
    df.to_csv(output_file, index=False)


if __name__ == "__main__":
    main()