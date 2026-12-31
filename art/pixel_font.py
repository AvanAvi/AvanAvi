"""A 5x7 bitmap font drawn as SVG paths, so no font has to load inside GitHub."""

from xml.sax.saxutils import escape


class PixelFont:
  """Turns text into one SVG path per string."""

  I_ADVANCE = 6
  # Each glyph is 5 columns, bit 0 is the top row. ASCII 32 to 126.
  S_GLYPHS = (
    "0000000000 00005F0000 0007000700 147F147F14 242A7F2A12 2313086462 3649562050 0005030000 "
    "001C224100 0041221C00 14083E0814 08083E0808 0050300000 0808080808 0060600000 2010080402 "
    "3E5149453E 00427F4000 4261514946 2141454B31 1814127F10 2745454539 3C4A494930 0171090503 "
    "3649494936 064949291E 0036360000 0056360000 0814224100 1414141414 0041221408 0201510906 "
    "324979413E 7E1111117E 7F49494936 3E41414122 7F4141221C 7F49494941 7F09090901 3E4149497A "
    "7F0808087F 00417F4100 2040413F01 7F08142241 7F40404040 7F020C027F 7F0408107F 3E4141413E "
    "7F09090906 3E4151215E 7F09192946 4649494931 01017F0101 3F4040403F 1F2040201F 3F4038403F "
    "6314081463 0708700807 6151494543 007F414100 0204081020 0041417F00 0402010204 4040404040 "
    "0001020400 2054545478 7F48444438 3844444420 384444487F 3854545418 087E090102 0C5252523E "
    "7F08040478 00447D4000 2040443D00 7F10284400 00417F4000 7C04180478 7C08040478 3844444438 "
    "7C14141408 081414187C 7C08040408 4854545420 043F444020 3C4040207C 1C2040201C 3C4030403C "
    "4428102844 0C5050503C 4464544C44 0008364100 00007F0000 0041360800 0804081008"
  )

  def __init__(self):
    """Decode the hex table once."""
    self.l_glyphs = [bytes.fromhex(s_hex) for s_hex in self.S_GLYPHS.split()]

  def width(self, s_text, f_px):
    """Return the drawn width of the text in SVG units."""
    return max(0, len(s_text) * self.I_ADVANCE - 1) * f_px

  def path(self, s_text, f_x, f_y, f_px, s_fill, s_extra=""):
    """Return the text as a path, with vertical runs of pixels merged."""
    l_parts = []
    for i_char, s_char in enumerate(s_text):
      i_code = ord(s_char) if 32 <= ord(s_char) <= 126 else ord("?")
      for i_col, i_bits in enumerate(self.l_glyphs[i_code - 32]):
        l_parts += self._runs(i_bits, f_x + (i_char * self.I_ADVANCE + i_col) * f_px, f_y, f_px)
    return f'<path fill="{s_fill}" {s_extra} d="{"".join(l_parts)}"/>'

  def _runs(self, i_bits, f_x, f_y, f_px):
    """Return the filled vertical runs of one glyph column."""
    l_runs, i_row = [], 0
    while i_row < 7:
      i_len = 0
      while i_row + i_len < 7 and i_bits >> (i_row + i_len) & 1:
        i_len += 1
      if i_len:
        l_runs.append(f"M{f_x:g} {f_y + i_row * f_px:g}h{f_px:g}v{i_len * f_px:g}h-{f_px:g}z")
      i_row += i_len + 1
    return l_runs


class SvgText:
  """Helpers for text that stays in a system monospace font."""

  S_FAMILY = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"

  @classmethod
  def line(cls, s_text, f_x, f_y, i_size, s_fill, s_extra=""):
    """Return one text element."""
    return (f'<text x="{f_x:g}" y="{f_y:g}" font-family="{cls.S_FAMILY}" font-size="{i_size}" '
            f'fill="{s_fill}" {s_extra}>{escape(s_text)}</text>')

  @staticmethod
  def wrap(s_text, i_width):
    """Split text into lines of at most i_width characters."""
    l_lines = [""]
    for s_word in s_text.split():
      if len(l_lines[-1]) + len(s_word) + 1 > i_width and l_lines[-1]:
        l_lines.append("")
      l_lines[-1] = f"{l_lines[-1]} {s_word}".strip()
    return l_lines
