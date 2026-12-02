"""
*dicom_parser* facilitates access to DICOM header information using the
subpackages and submodules documented below.

.. deprecated:: 1.3.0
   *dicom_parser* is no longer maintained, and 1.3.0 is its last release. See
   the README for a maintained replacement for each feature.
"""
import warnings

#: Shown on import: the package is deprecated and gets no further fixes.
DEPRECATION_MESSAGE = (
    "dicom_parser is deprecated and no longer maintained; 1.3.0 is its last "
    "release. See https://github.com/open-dicom/dicom_parser#readme for a "
    "maintained replacement for each feature."
)
warnings.warn(DEPRECATION_MESSAGE, DeprecationWarning, stacklevel=2)

from dicom_parser.header import Header  # noqa: E402
from dicom_parser.image import Image  # noqa: E402
from dicom_parser.series import Series  # noqa: E402
from dicom_parser.utils.read_file import read_file  # noqa: E402
