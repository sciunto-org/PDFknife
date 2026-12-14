import argparse

from PDFknife import __version__, setup_logging
from PDFknife import split


def main():
    parser = argparse.ArgumentParser(
        description='Split a multi-page PDF into separate single-page PDFs',
        epilog='Each page becomes its own file.')
    parser.add_argument('--version', action='version', version=__version__)
    parser.add_argument('-d', '--debug', action='store_true',
                        default=False, help='enable debug logging')
    parser.add_argument('pdf', metavar='PDF', nargs='+', help='input PDF file(s)')
    parser.add_argument('-o', help='output pattern (default: PAGE-<n>-<input>)',
                        required=False, default=None)
    args = parser.parse_args()

    logger = setup_logging(args.debug)
    logger.debug(f'Script arguments: {args}')

    for f in args.pdf:
        split(f, output=args.o)
