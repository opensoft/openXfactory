"""Old name of `scripts.contract_files.content`.

Kept until a breaking release removes it.
"""

import sys
import warnings

warnings.warn(
    f"{__name__} is deprecated and will be removed in a breaking release; "
    "use scripts.contract_files.content",
    FutureWarning,
    stacklevel=2,
)

from scripts.contract_files import content as _new  # noqa: E402

sys.modules[__name__] = _new
