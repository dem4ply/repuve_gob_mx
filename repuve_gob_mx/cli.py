# -*- coding: utf-8 -*-
import argparse
import logging
import sys

from chibi.config import basic_config
# from chibi.config import basic_config, load as load_config
from chibi.config import default_file_load
# from chibi.config import configuration
from repuve_gob_mx import repuve_gob_mx
from chibi_browser.snippet import wait_to_browser_close
from chibi.file import Chibi_path


default_file_load( 'repuve_gob_mx.py', touch=False )
logger = logging.getLogger( 'repuve_gob_mx.cli' )

parser = argparse.ArgumentParser(
    description="Herramienta para extraer datos de www2.repuve.gob.mx",
    fromfile_prefix_chars='@'
)

"""
parser.add_argument(
    "params", nargs='+', metavar="params",
    help="argumentos de cli" )
"""

parser.add_argument(
    "--download_folder", dest="download_folder", required=True,
    type=Chibi_path, help="directorio de descarga de los pdfs", )

parser.add_argument(
    "--log_level", dest="log_level", default="INFO",
    help="nivel de log", )

sub_parsers = parser.add_subparsers(
    dest='command', help='sub-command help' )

parser_vin = sub_parsers.add_parser(
    'vin',
    help=( 'descarga la informacion usando el vin' ), )

parser_vin.add_argument(
    "vin", metavar="vin", help="vin a buscar" )

parser_plate = sub_parsers.add_parser(
    'plate',
    help=( 'descarga la informacion usando la placa' ), )

parser_plate.add_argument(
    "plate", metavar="plate", help="placa a buscar" )

parser_browser = sub_parsers.add_parser(
    'browser',
    help=(
        'abre el navegador para entrar a '
        'https://www2.repuve.gob.mx:8443/ciudadania/'
    ), )


def main():
    """Console script for repuve_gob_mx."""
    args = parser.parse_args()
    basic_config( args.log_level )
    download_folder = args.download_folder
    if not download_folder.exists:
        download_folder.mkdir()

    if args.command == 'browser':
        logger.info( "abriendo navegador" )
        repuve_gob_mx.wait_inputs()
        wait_to_browser_close( repuve_gob_mx )

    elif args.command == 'plate':
        form = { 'plate': args.plate }
        data = repuve_gob_mx.get( form )
        print( data )
        pdfs = repuve_gob_mx.download_pdf( form )
        for pdf in pdfs:
            pdf.move( download_folder )
        import pdb
        pdb.set_trace()
        pass
    elif args.command == 'vin':
        form = { 'vin': args.vin }
        data = repuve_gob_mx.get( form )
        print( data )
        pdfs = repuve_gob_mx.download_pdf( form )
        for pdf in pdfs:
            pdf.move( download_folder )
        import pdb
        pdb.set_trace()
        pass
    else:
        raise NotImplementedError(
            f"commando {args.command} no implementado" )

    """
    for i, a in args.params:
        print( f"argumento {i}: {a}" )
    """
    return 0


if __name__ == "__main__":
    sys.exit(main())  # pragma: no cover
