"""A minimal stub of the freezegun library for testing purposes.
It provides a ``freeze_time`` context manager that simply yields without
modifying the system clock. This satisfies imports in the test suite
without adding external dependencies.
"""
import contextlib
from datetime import datetime

@contextlib.contextmanager
def freeze_time(target_time):
    """Yield a context where ``datetime.now`` is not altered.
    The real freezegun alters time globally; for our tests we only need
    the context manager to exist so the code can run.
    """
    yield

"""# End of stub"""