
import subprocess
import logging

from ._utils import default_output

logger = logging.getLogger()


def shrink(filenames, level='printer'):
    """
    Compress PDFs

    screen : 72dpi
    ebook : 150dpi
    printer : 300dpi
    prepress : 300dpi

    :param filenames: PDF filepaths
    """
    if level == 'all':
        levels = ['screen', 'ebook', 'printer', 'prepress']
    else:
        levels = [level, ]

    for level in levels:
        for filename in filenames:
            output = default_output(f'SHRUNK-{level}', filename)
            command = ['gs',
                       '-sDEVICE=pdfwrite',
                       '-dCompatibilityLevel=1.4',
                       '-dPDFSETTINGS=/' + level,
                       '-dNOPAUSE',
                       '-dQUIET',
                       '-dBATCH',
                       '-sOutputFile=' + output,
                       filename]
            logger.debug(f'Executed command: {command}')
            subprocess.run(command, check=True)
