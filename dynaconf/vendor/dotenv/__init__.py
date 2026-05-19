from .compat import IS_TYPE_CHECKING
from .main import load_dotenv, get_key, set_key, unset_key, find_dotenv, dotenv_values

if IS_TYPE_CHECKING:
    from typing import Any, Optional




def get_cli_string(path=None, action=None, key=None, value=None, quote=None):
    # type: (Optional[str], Optional[str], Optional[str], Optional[str], Optional[str]) -> str
    """Returns a string suitable for running as a shell script.

    Useful for converting an arguments passed to a fabric task
    to be passed to a `local` or `run` command.
    """
    pass


__all__ = ['get_cli_string',
           'load_dotenv',
           'dotenv_values',
           'get_key',
           'set_key',
           'unset_key',
           'find_dotenv',
           'load_ipython_extension']
