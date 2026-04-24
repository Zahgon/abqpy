import re
from functools import partial
from typing import Tuple

from . import __version__ as version


def class_or_module_link(
    type: str,
    class_or_module_name: str,
    prefix="",
    suffix="",
    label=None,
) -> Tuple[str, str]:
    """Generate a link to the Abaqus class documentation.

    Parameters
    ----------
    type : str
        Type of the object, 'class' or 'module'.
    class_or_module_name : str
        The name of the class or module.
    prefix : str
        The prefix to the class or module name.
    suffix : str
        The suffix to the class name.
    label : str
        The label to use for the link.

    Returns
    -------
    str
        The link to the documentation.
    str
        The link with label.
    """
    pass


def method_or_function_link(
    type: str,
    class_or_module_name: str,
    method_or_function_name: str,
    prefix="",
    suffix="",
    label=None,
) -> Tuple[str, str]:
    """Generate a link to the Abaqus function documentation.

    Parameters
    ----------
    type : str
        Type of the object, 'method' or 'function'.
    class_or_module_name : str
        The name of the module.
    method_or_function_name : str
        The name of the function.
    prefix : str
        The prefix to the class or module name.
    suffix : str
        The suffix to the class name.
    label : str
        The label to use for the link.

    Returns
    -------
    str
        The link to the documentation.
    str
        The link with label.
    """
    pass


def add_link_in_class_or_module_docstring(
    type: str,
    class_or_module_name: str,
    docstring: str,
    prefix="",
    suffix="",
    label=None,
) -> str:
    """Add a link to the Abaqus documentation to the docstring for classes or modules.

    Parameters
    ----------
    type : str
        Type of the object, 'class' or 'module'.
    class_or_module_name : str
        The name of the class or module.
    docstring : str
        The docstring.
    prefix : str
        The prefix to the class or module name.
    suffix : str
        The suffix to the class name.
    label : str
        The label to use for the link.

    Returns
    -------
    str
        The docstring with the link to the Abaqus documentation.
    """
    pass


add_link_in_class_docstring = partial(add_link_in_class_or_module_docstring, "class")
add_link_in_module_docstring = partial(add_link_in_class_or_module_docstring, "module")


def add_link_in_method_or_function_docstring(
    type: str,
    class_or_module_name: str,
    method_or_function_name: str,
    docstring: str,
    prefix="",
    suffix="",
    label=None,
) -> str:
    """Add a link to the Abaqus documentation to the docstring for methods or functions.

    Parameters
    ----------
    type : str
        Type of the object, 'method' or 'function'.
    class_or_module_name : str
        The name of the module.
    method_or_function_name : str
        The name of the function.
    docstring : str
        The docstring.
    prefix : str
        The prefix to the class or module name.
    suffix : str
        The suffix to the class name.
    label : str
        The label to use for the link.

    Returns
    -------
    str
        The docstring with the link to the Abaqus documentation.
    """
    pass


add_link_in_method_docstring = partial(add_link_in_method_or_function_docstring, "method")
add_link_in_function_docstring = partial(add_link_in_method_or_function_docstring, "function")


def abaqus_function_doc(func):
    """Add a link to the Abaqus documentation to the docstring of the function."""
    pass


def _process_class_name(class_name: str) -> str:
    """Process the class name."""
    pass


class_suffix = {
    "AdaptivityModel": "kar",
    "AssemblyModel": "asm",
    "EditMeshAssembly": "edt",
    "EditMeshPart": "edt",
    "InteractionModel": "itn",
    "MeshAssembly": "mgn",
    "MeshPart": "mgn",
    "RegionAssembly": "reg",
    "RegionPart": "reg",
}


def abaqus_method_doc(method):
    """Add a link to the Abaqus documentation to the docstring of the method."""
    pass


def abaqus_class_doc(cls):
    """Add a link to the Abaqus documentation to the docstring of the class."""
    pass
