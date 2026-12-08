import gc
import os
import tempfile
import unittest

from eco_automotive_search_index import EcoAutomotiveSearchIndexStore


class StoreTests(unittest.TestCase):
    def test_append_and_verify(self) -> None:
        descriptor, database = tempfile.mkstemp(suffix=".sqlite")
        os.close(descriptor)
        try:
            store = EcoAutomotiveSearchIndexStore(database)
            store.append({"kind": "demo", "status": "active"})
            store.append({"kind": "demo", "status": "complete"})
            self.assertTrue(store.verify())
        finally:
            gc.collect()
            if os.path.exists(database):
                os.unlink(database)


if __name__ == "__main__":
    unittest.main()
