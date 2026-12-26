import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest.mock import patch

from PySide6.QtWidgets import QApplication

from MainWind import MainWind


class WordSaveTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / "words.json"
        with patch("MainWind.pyttsx3.init"):
            self.window = MainWind(self.app, self.path)
        self.addCleanup(self.window.deleteLater)
        word = SimpleNamespace(meanings=[], all_synonyms=[], all_antonyms=[], phonetic="")
        self.enterContext(patch("MainWind.Word", return_value=word))
        self.warning = self.enterContext(patch("MainWind.QMessageBox.warning"))

    def test_additions_share_one_batch_and_close_flushes_the_remainder(self):
        for n in range(9):
            self.window.add_word_out(str(n))
        self.window.add_word_out("0")
        self.assertFalse(self.path.exists())
        self.window.word_input.setText("tenth")
        self.window.add_word()
        self.assertEqual(len(json.loads(self.path.read_text())), 10)
        self.window.add_word_out("last")
        self.assertTrue(self.window.close())
        self.assertIn("last", json.loads(self.path.read_text()))
        self.warning.assert_not_called()

    def test_timer_flush_and_explicit_save_cancel_pending_work(self):
        self.window.add_word_out("first")
        self.assertTrue(self.window.save_timer.isActive())
        self.window.save_timer.timeout.emit()
        self.assertIn("first", json.loads(self.path.read_text()))
        self.window.add_word_out("second")
        del self.window.learned_words["first"]
        self.window.save_words()
        self.assertFalse(self.window.save_timer.isActive())
        self.assertEqual(list(json.loads(self.path.read_text())), ["second"])

    def test_save_error_blocks_close_and_pending_words_can_be_retried(self):
        self.window.add_word_out("pending")
        with patch.object(Path, "write_text", side_effect=OSError("disk full")):
            self.assertFalse(self.window.close())
        self.warning.assert_called_once()
        self.assertTrue(self.window.close())
        self.assertIn("pending", json.loads(self.path.read_text()))

    def test_switching_files_saves_to_the_old_path_first(self):
        other = self.path.with_name("other.json")
        other.write_text("{}")
        self.window.add_word_out("pending")
        self.window.openSettings()
        settings = self.window.settingsWindow
        self.addCleanup(settings.close)
        with patch("settingsWindow.QFileDialog.getOpenFileName", return_value=(str(other), "")):
            with patch.object(Path, "write_text", side_effect=OSError("disk full")):
                settings.words_file_button.click()
            self.assertEqual(self.window.words_file, self.path)
            settings.words_file_button.click()
        self.assertIn("pending", json.loads(self.path.read_text()))
        self.assertEqual(self.window.words_file, other)
        self.assertEqual(self.window.learned_words, {})
        self.assertEqual(other.read_text(), "{}")
