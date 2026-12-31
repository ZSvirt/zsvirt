"""Regression tests for the ignoredisk rules in Kickstart templates."""

import subprocess
import tempfile
import unittest
from pathlib import Path

TEMPLATE_DIR = Path(__file__).resolve().parents[1]
PRE_START = "%pre"
PRE_END = "### NECESSARY: PRE SCRIPTS FOR ZSTACK"
USB_PATH = "pci-0000:00:14.0-usb-0:3:1.0-scsi-0:0:0:0"


class IgnorediskTemplateTest(unittest.TestCase):
    def _pre_script(self, template):
        text = template.read_text(encoding="utf-8")
        start = text.index(PRE_START)
        start = text.index("\n", start) + 1
        end = text.index(PRE_END, start)
        return text[start:end]

    def _render(self, template, devices, usb=False):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            dev = root / "dev"
            by_path = dev / "disk" / "by-path"
            by_path.mkdir(parents=True)
            for device in devices:
                (dev / device).touch()
            if usb:
                (by_path / USB_PATH).touch()
            output = root / "ignoredisk.cfg"
            script = (
                self._pre_script(template)
                .replace("/dev/", str(dev) + "/")
                .replace("/tmp/ignoredisk.cfg", str(output))
            )
            # The original fragments rely on ls returning non-zero when a
            # device is absent, so run them like %pre: without errexit and
            # with a final successful command.
            result = subprocess.run(
                ["sh", "-u", "-c", script + "\ntrue"],
                text=True,
                capture_output=True,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            return output.read_text(encoding="utf-8").strip(), dev

    def test_usb_install_media_is_excluded_without_overwriting_the_rule(self):
        for template in sorted(TEMPLATE_DIR.glob("*.cfg")):
            with self.subTest(template=template.name):
                rule, dev = self._render(template, ("sda", "sdb"), usb=True)
                self.assertEqual(
                    rule,
                    "ignoredisk --drives={}/disk/by-path/*usb*".format(dev),
                )

    def test_fixed_disk_fallback_preserves_existing_selection_order(self):
        cases = (
            (("sda",), "ignoredisk --only-use=sda"),
            (("hda", "sda"), "ignoredisk --only-use=sda"),
            (("hda",), "ignoredisk --only-use=hda"),
            (("vda", "hda"), "ignoredisk --only-use=hda"),
            (("vda",), "ignoredisk --only-use=vda"),
            ((), ""),
        )
        for template in sorted(TEMPLATE_DIR.glob("*.cfg")):
            for devices, expected in cases:
                with self.subTest(template=template.name, devices=devices):
                    rule, _ = self._render(template, devices)
                    self.assertEqual(rule, expected)


if __name__ == "__main__":
    unittest.main()
