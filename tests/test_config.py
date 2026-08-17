import tomlkit

from aw_qt.config import default_config


def test_aw_notify_is_autostarted_in_normal_and_testing_modes():
    config = tomlkit.parse(default_config)

    assert "aw-notify" in config["aw-qt"]["autostart_modules"]
    assert "aw-notify" in config["aw-qt-testing"]["autostart_modules"]
