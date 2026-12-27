"""Command-line arguments for Solaris."""

import argparse #used to handle command-line arguments.


def parse_args(argv=None): #reads and processes user inputs.
    """Parse command-line arguments for Solaris."""
    parser = argparse.ArgumentParser( #brief description of the function's purpose
        description="Simulate photovoltaic energy production in Italy."
    )

    return parser.parse_args(argv)
