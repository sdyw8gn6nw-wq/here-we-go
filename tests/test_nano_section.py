import pathlib
import unittest


PAGE = (pathlib.Path(__file__).resolve().parent.parent / "index.html").read_text(encoding="utf-8")

# Every element id that mountCoin({prefix: "xno"}) looks up on the page.
CHART_IDS = [
    "spot", "meta", "chart-message", "readout", "chart-wrap", "chart",
    "table-body", "heading", "note", "ranges", "status", "caption", "placeholder",
]


class NanoSectionTest(unittest.TestCase):
    def test_nano_section_has_every_chart_element(self):
        for suffix in CHART_IDS:
            self.assertIn('id="xno-%s"' % suffix, PAGE)

    def test_nano_uses_coingecko_nano_series(self):
        self.assertIn('prefix: "xno"', PAGE)
        self.assertIn('ticker: "XNO"', PAGE)
        self.assertIn('coinId: "nano"', PAGE)
        self.assertIn('href: "https://www.coingecko.com/en/coins/nano"', PAGE)

    def test_nano_counts_toward_chart_readiness(self):
        self.assertIn('"btc", "xno"', PAGE)


if __name__ == "__main__":
    unittest.main()
