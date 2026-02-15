"""Stubs generated automatically from Nuke's internal interpreter."""
from __future__ import annotations
import sys
import typing
from typing import *
import nuke
import PySide2
from PySide2.QtWidgets import *
from . import *
from typing import Any

class PackageInfo(object):
    """

    """
    def __init__(self) -> Any:
        """
        Initialize self.  See help(type(self)) for accurate signature.
        """
        ...
    def from_dict(self,*args: Any, **kwargs: Any) -> Any:
        """
        classmethod(function) -> method

        Convert a function to be a class method.

        A class method receives the class as implicit first argument,
        just like an instance method receives the instance.
        To declare a class method, use this idiom:

          class C:
              @classmethod
              def f(cls, arg1, arg2, ...):
                  ...

        It can be called either on the class (e.g. C.f()) or on an instance
        (e.g. C().f()).  The instance is ignored except for its class.
        If a class method is called for a derived class, the derived class
        object is passed as the implied first argument.

        Class methods are different than C++ or Java static methods.
        If you want those, see the staticmethod builtin.
        """
        ...
    def to_dict(self) -> Any:
        """

        """
        ...
    def from_json(self,*args: Any, **kwargs: Any) -> Any:
        """
        classmethod(function) -> method

        Convert a function to be a class method.

        A class method receives the class as implicit first argument,
        just like an instance method receives the instance.
        To declare a class method, use this idiom:

          class C:
              @classmethod
              def f(cls, arg1, arg2, ...):
                  ...

        It can be called either on the class (e.g. C.f()) or on an instance
        (e.g. C().f()).  The instance is ignored except for its class.
        If a class method is called for a derived class, the derived class
        object is passed as the implied first argument.

        Class methods are different than C++ or Java static methods.
        If you want those, see the staticmethod builtin.
        """
        ...
    def to_json(self, filepath) -> Any:
        """

        """
        ...
    @property
    def __dict__(self) -> Any:
        """
        dictionary for instance variables (if defined)
        """
        ...
