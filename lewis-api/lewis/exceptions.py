class LewisError(Exception):
    """Base class for exceptions in the Lewis module."""


class BadMolecule(LewisError):
    """Invalid molecule format or invalid elements in the molecule."""


class ModelLimitReached(LewisError):
    """The molecule cannot be processed with the current model due to its complexity or size."""

