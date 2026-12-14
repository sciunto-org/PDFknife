import argparse

from PDFknife import __version__, setup_logging
from PDFknife import even_page


def main():
    parser = argparse.ArgumentParser(
        description='Add a blank page if the PDF has an odd number of pages',
        epilog='The output always has an even number of pages: if the input has an odd count, a blank page (sized like page 1) is appended.')
    parser.add_argument('--version', action='version', version=__version__)
    parser.add_argument('-d', '--debug', action='store_true',
                        default=False, help='enable debug logging')
    parser.add_argument('pdf', metavar='PDF', nargs='+', help='input PDF file(s)')
    args = parser.parse_args()

    logger = setup_logging(args.debug)
    logger.debug(f'Script arguments: {args}')

    for f in args.pdf:
        even_page(f)
