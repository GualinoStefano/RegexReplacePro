# -*- coding: utf-8 -*-
"""Loader dei moduli: 'import Modules' -> Modules.Settings, ..."""
import importlib
import sys

import modules


class ModulesLoader(object):
    def __init__(self):
        self.__modules = {}
        self.loadModules()

    def _loadModule(self, name):
        module = importlib.import_module(name)
        obj = getattr(module, 'Module')(self)
        self.__modules[obj.name()] = obj

    def loadModules(self):
        for i in modules.list:
            self._loadModule("modules.%s" % i)

    def access(self, module):
        try:
            return self.__modules[module]
        except KeyError:
            raise RuntimeError("Trying to access an unloaded module: %s, refer to documentation "
                               "for your list of modules" % module)

    def __getattr__(self, module):
        if module.startswith('_'):
            raise AttributeError(module)
        return self.access(module)

    def __str__(self):
        return str(self.__modules)


sys.modules[__name__] = ModulesLoader()
