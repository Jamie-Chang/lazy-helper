from lazy_helper import Lazy


__lazy__ = Lazy()
__lazy__("typing")  # same as `import typing`
__lazy__("typing", "TypedDict")  # same as `from typing import TypedDict`
__lazy__("typing", as_="tp")  # `import typing as tp`
__lazy__("typing", "TypedDict", as_="TD")  # `from typing import TypedDict as TD`

__all__ = __lazy__.__all__  # type: ignore
__dir__ = __lazy__.__dir__
__getattr__ = __lazy__.__getattr__
