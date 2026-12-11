"""Files from outside (backup archives, uploaded filenames) must never write
outside the Lemur data folder."""
from tests import sandbox  # noqa: F401  (must be first: isolates user folders)

import io
import os
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest import mock

import store


def _backup(entries):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, 'w') as zf:
        zf.writestr('lemur-backup.json', '{}')
        for name, data in entries.items():
            zf.writestr(name, data)
    return buf.getvalue()


class PathSafety(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.outer = Path(self._tmp.name)
        self.data = self.outer / 'data'
        self.data.mkdir()
        self._env = mock.patch.dict(os.environ, {'LEMUR_DATA_DIR': str(self.data)})
        self._env.start()
        self.s = store.DataStore()

    def tearDown(self):
        self._env.stop()
        self._tmp.cleanup()

    def _outside_files(self):
        return [p for p in self.outer.rglob('*')
                if p.is_file() and self.data not in p.parents]

    def test_restore_refuses_parent_dir_escape(self):
        for mode in ('merge', 'replace'):
            res = self.s.import_library(
                _backup({'data/books/../../ESCAPED.txt': 'x'}), mode=mode)
            self.assertFalse(res['success'], mode)
        self.assertEqual(self._outside_files(), [])

    def test_restore_refuses_absolute_path(self):
        target = self.outer / 'ABS.txt'
        res = self.s.import_library(
            _backup({'data/' + target.as_posix(): 'x'}), mode='replace')
        self.assertFalse(res['success'])
        self.assertFalse(target.exists())

    def test_refused_replace_keeps_existing_data(self):
        (self.data / 'library.json').write_text('[]', encoding='utf-8')
        self.s.import_library(_backup({'data/../ESCAPED.txt': 'x'}), mode='replace')
        self.assertTrue((self.data / 'library.json').exists())

    def test_normal_restore_still_works(self):
        res = self.s.import_library(
            _backup({'data/books/b1/notes.txt': 'hello'}), mode='replace')
        self.assertTrue(res['success'])
        self.assertEqual((self.data / 'books' / 'b1' / 'notes.txt').read_text(), 'hello')

    def test_wallpaper_extension_cannot_escape(self):
        p = self.s.save_wallpaper(b'img', '/../../ESCAPED')
        self.assertEqual(p.parent, self.data)
        self.assertEqual(p.name, 'wallpaper.jpg')
        self.assertEqual(self._outside_files(), [])

    def test_wallpaper_keeps_real_image_extension(self):
        self.assertEqual(self.s.save_wallpaper(b'img', 'PNG').name, 'wallpaper.png')


if __name__ == '__main__':
    unittest.main()
