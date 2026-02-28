# -*- coding: utf-8 -*-
import argparse
import sys

from chibi.config import basic_config, load as load_config
from chibi.config import default_file_load, configuration


default_file_load( 'repuve_gob_mx.py', touch=False )
parser = argparse.ArgumentParser(
    description="Herramienta para extraer datos de www2.repuve.gob.mx", fromfile_prefix_chars='@'
)

parser.add_argument(
    "params", nargs='+', metavar="params",
    help="argumentos de cli" )

parser.add_argument(
    "--log_level", dest="log_level", default="INFO",
    help="nivel de log",


def main():
    """Console script for repuve_gob_mx."""
    parser = argparse.ArgumentParser()
    args = parser.parse_args()
    basic_config( args.log_level )

    for i, a in args.params:
        print( f"argumento {i}: {a}" )

    print( "Cambia este mensaje enrepuve_gob_mx.cli.main" )
    return 0


if __name__ == "__main__":
    sys.exit(main())  # pragma: no cover
