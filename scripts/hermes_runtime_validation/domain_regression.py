"""Old name of `scripts.contract_release.domain_regression`.

Kept until a breaking release removes it.
"""

import sys
import warnings

warnings.warn(
    f"{__name__} is deprecated and will be removed in a breaking release; "
    "use scripts.contract_release.domain_regression",
    FutureWarning,
    stacklevel=2,
)

from scripts.contract_release import domain_regression as _new  # noqa: E402

sys.modules[__name__] = _new
