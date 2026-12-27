"""Command-line arguments for Solaris."""

import argparse #used to handle command-line arguments.


def parse_args(argv=None): #reads and processes user inputs.
    """Parse command-line arguments for Solaris."""
    parser = argparse.ArgumentParser( #brief description of the function's purpose
        description="Simulate photovoltaic energy production in Italy."
    )
    parser.add_argument(
        "--city",
        required=True,
        help="Name of the Italian municipality (e.g. Belluno)"
    )

    parser.add_argument(
        "--province",
        required=True,
        help="Two-letter province code (e.g. BL)"
    )

    return parser.parse_args(argv)
