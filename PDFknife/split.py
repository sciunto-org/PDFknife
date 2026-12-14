import os.path
import logging

import pypdf

from ._utils import default_output

logger = logging.getLogger()


def split(filename, output=None, outpath=None):
    """
    Split PDFs

    :param filename: PDF filepath
    :param output: PDF output
    :param outpath: path output
    """
    logger.debug(f'Split {filename}, with {output} in {outpath}')
    if output is None:
        output = default_output('PAGE-%05d_', filename)
    if outpath is not None:
        output = os.path.join(outpath, output)

    reader = pypdf.PdfReader(filename)
    for i, page in enumerate(reader.pages, start=1):
        writer = pypdf.PdfWriter()
        writer.add_page(page)
        with open(output % i, 'wb') as f:
            writer.write(f)
